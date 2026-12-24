"""The cart lives in the session: no login needed to shop."""
from decimal import Decimal

from .models import Product

SESSION_KEY = "asly_cart"
MAX_PER_LINE = 20


class Cart:
    def __init__(self, request):
        self.session = request.session
        data = self.session.get(SESSION_KEY)
        if not isinstance(data, dict):
            data = {}
        self.data = data

    # -- helpers ---------------------------------------------------------
    @staticmethod
    def make_key(product_id: int, size: str) -> str:
        return f"{product_id}:{size or 'one-size'}"

    def _save(self) -> None:
        self.session[SESSION_KEY] = self.data
        self.session.modified = True

    def clear(self) -> None:
        self.session.pop(SESSION_KEY, None)
        self.session.modified = True

    # -- writing ---------------------------------------------------------
    def add(self, product: Product, size: str = "", quantity: int = 1) -> None:
        key = self.make_key(product.id, size)
        current = self.data.get(key, {}).get("qty", 0)
        self.data[key] = {
            "product_id": product.id,
            "size": size,
            "qty": min(current + quantity, MAX_PER_LINE),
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

    # -- reading ---------------------------------------------------------
    def __len__(self) -> int:
        return sum(line["qty"] for line in self.data.values())

    def items(self) -> list[dict]:
        if not self.data:
            return []
        ids = [line["product_id"] for line in self.data.values()]
        products = Product.objects.filter(id__in=ids)
        by_id = {p.id: p for p in products}
        lines = []
        stale = []
        for key, line in self.data.items():
            product = by_id.get(line["product_id"])
            if product is None:
                stale.append(key)
                continue
            qty = line["qty"]
            lines.append(
                {
                    "key": key,
                    "product": product,
                    "size": line.get("size", ""),
                    "quantity": qty,
                    "line_total": product.price * qty,
                }
            )
        if stale:
            for key in stale:
                self.data.pop(key, None)
            self._save()
        lines.sort(key=lambda item: item["product"].name_en)
        return lines

    @property
    def subtotal(self) -> Decimal:
        return sum((item["line_total"] for item in self.items()), Decimal("0.00"))
