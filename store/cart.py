"""The cart, kept in the session so nobody has to make an account to shop.

The session holds one small dict: line key -> {product_id, size, qty}. Prices
are always read from the database, never from the session, so a price change in
the admin is picked up straight away.
"""

from decimal import Decimal

from .models import Product

# Where the cart lives inside request.session.
SESSION_KEY = "asly_cart"

# The most pieces of one piece (same product and size) a single cart may hold.
MAX_PER_LINE = 20


class Cart:
    """A thin wrapper over the session dict, with the pieces resolved from the database."""

    def __init__(self, request):
        self.session = request.session
        stored = self.session.get(SESSION_KEY)
        self.data = stored if isinstance(stored, dict) else {}

    @staticmethod
    def make_key(product_id: int, size: str) -> str:
        """One line per product and size: "12:30", or "12:one-size" when it has no sizes."""
        return f"{product_id}:{size or 'one-size'}"

    def _save(self) -> None:
        """Write the dict back to the session and mark it changed."""
        self.session[SESSION_KEY] = self.data
        self.session.modified = True

    def clear(self) -> None:
        """Empty the cart, after an order is placed."""
        self.session.pop(SESSION_KEY, None)
        self.session.modified = True

    # -- changing the cart ------------------------------------------------
    def add(self, product: Product, size: str = "", quantity: int = 1) -> None:
        """Add pieces to a line, creating it if it is new, capped at MAX_PER_LINE."""
        key = self.make_key(product.id, size)
        already_in_cart = self.data.get(key, {}).get("qty", 0)
        self.data[key] = {
            "product_id": product.id,
            "size": size,
            "qty": min(already_in_cart + quantity, MAX_PER_LINE),
        }
        self._save()

    def set_quantity(self, key: str, quantity: int) -> None:
        """Set a line's quantity; zero or less removes the line."""
        if key not in self.data:
            return
        if quantity <= 0:
            self.data.pop(key, None)
        else:
            self.data[key]["qty"] = min(quantity, MAX_PER_LINE)
        self._save()

    def remove(self, key: str) -> None:
        """Remove one line."""
        if key in self.data:
            self.data.pop(key, None)
            self._save()

    # -- reading the cart -------------------------------------------------
    def __len__(self) -> int:
        """How many pieces in total, counting quantities: the number in the header."""
        return sum(line["qty"] for line in self.data.values())

    def items(self) -> list[dict]:
        """Every line with its product, size, quantity and line total.

        Lines whose product has been deleted since are dropped on the way out.
        """
        if not self.data:
            return []

        product_ids = [line["product_id"] for line in self.data.values()]
        products_by_id = {
            product.id: product for product in Product.objects.filter(id__in=product_ids)
        }

        lines = []
        stale_keys = []
        for key, line in self.data.items():
            product = products_by_id.get(line["product_id"])
            if product is None:
                stale_keys.append(key)
                continue
            quantity = line["qty"]
            lines.append(
                {
                    "key": key,
                    "product": product,
                    "size": line.get("size", ""),
                    "quantity": quantity,
                    "line_total": product.price * quantity,
                }
            )

        if stale_keys:
            for key in stale_keys:
                self.data.pop(key, None)
            self._save()

        lines.sort(key=lambda item: item["product"].name_en)
        return lines

    @property
    def subtotal(self) -> Decimal:
        """The sum of every line, before delivery."""
        return sum((item["line_total"] for item in self.items()), Decimal("0.00"))
