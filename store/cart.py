"""The cart lives in the session, so nobody needs an account to shop."""

from decimal import Decimal

from .models import Product

# Where the cart lives inside request.session.
SESSION_KEY = "asly_cart"

# The most pieces of one piece (same product and size) a single cart may hold.
MAX_PER_LINE = 20


class Cart:
    def __init__(self, request):
        self.session = request.session
        stored = self.session.get(SESSION_KEY)
        self.data = stored if isinstance(stored, dict) else {}

    @staticmethod
    def make_key(product_id: int, size: str) -> str:
        return f"{product_id}:{size or 'one-size'}"

    def _save(self) -> None:
        self.session[SESSION_KEY] = self.data
        self.session.modified = True

    def clear(self) -> None:
        self.session.pop(SESSION_KEY, None)
        self.session.modified = True

    # -- changing the cart ------------------------------------------------
    def add(self, product: Product, size: str = "", quantity: int = 1) -> None:
        key = self.make_key(product.id, size)
        already_in_cart = self.data.get(key, {}).get("qty", 0)
        self.data[key] = {
            "product_id": product.id,
            "size": size,
            "qty": min(already_in_cart + quantity, MAX_PER_LINE),
        }
        self._save()

    def set_quantity(self, key: str, quantity: int) -> None:
        if key not in self.data:
            return
        if quantity <= 0:
            self.data.pop(key, None)
        else:
            self.data[key]["qty"] = min(quantity, MAX_PER_LINE)
        self._save()

    def remove(self, key: str) -> None:
        if key in self.data:
            self.data.pop(key, None)
            self._save()

    # -- reading the cart -------------------------------------------------
    def __len__(self) -> int:
        return sum(line["qty"] for line in self.data.values())

    def items(self) -> list[dict]:
        """Lines whose product has been deleted are dropped on the way out."""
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
        return sum((item["line_total"] for item in self.items()), Decimal("0.00"))
