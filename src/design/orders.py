"""
Order - данные заказа.
Discount - общий интерфейс скидки(паттерн Strategy).
FixedDiscount/PercentageDiscount/LoyaltyDiscount - конкретные стратегии.
DiscountSelector -выбирает самую выгодную применимую скидку.
"""


from decimal import Decimal


@dataclass
class Order:
    """There is no need to describe anything here."""

    id: int
    amount: Decimal
    is_loyal_customer: bool = False


class Discount(...):

    def is_applicable(self, order: Order) -> bool:
        ...

    def calculate(self, order: Order) -> Decimal:
        ...


class FixedDiscount(Discount):
    def __init__(self, amount: Decimal):
        self.amount = amount

    def is_applicable(self, order: Order) -> bool:
        return True

    def calculate(self, order: Order) -> Decimal:
        return min(self.amount, order.amount)


class PercentageDiscount(Discount):
    def __init__(self, percent: Decimal):
        self.percent = percent

    def is_applicable(self, order: Order) -> bool:
        return True

    def calculate(self, order: Order) -> Decimal:
        return order.amount * self.percent / 100


class LoyaltyDiscount(Discount):
    def __init__(self, percent: Decimal):
        self.percent = percent

    def is_applicable(self, order: Order) -> bool:
        return order.is_loyal_customer

    def calculate(self, order: Order) -> Decimal:
        return order.amount * self.percent / 100


class DiscountSelector:
    def __init__(self, discounts: list[Discount]):
        self.discounts = discounts

    def apply_best(self, order: Order) -> Decimal:
        ...
        return best.calculate(order)
