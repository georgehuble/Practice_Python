# money.py
from .exceptions import NotComparisonException, NegativeValueException


class Money:

    def __init__(self, value, currency):
        self.value = value
        self.currency = currency

    def __add__(self, other):
        if self.currency != other.currency:
            raise NotComparisonException(
                "Складывать разные валютымежду собой нельзя!"
                )
        return Money(value=self.value + other.value, currency=self.currency)

    def __sub__(self, other):
        return Money(value=self.value - other.value, currency=self.currency)

    def __eq__(self, other):
        if isinstance(other, Money):
            return (
                self.value == other.value
                and self.currency == other.currency
            )
        return False

    def __ne__(self, other):
        try:
            return Money(value=self.value, currency=self.currency != other)
        except NotComparisonException:
            raise NotComparisonException(
                "Складывать разные валюты между собой нельзя!"
                )


class Wallet:

    def __init__(self, money):
        self.currencies = {money.currency: money}

    def __getitem__(self, index):
        if index in self.currencies:
            return self.currencies[index]
        self.money = Money(value=0, currency=index)
        return self.money

    def __delitem__(self, item):
        try:
            del self.currencies[item]
        except KeyError:
            f"На счету нет {item}"

    def __len__(self):
        return len(self.currencies)

    def __contains__(self, item):
        return item in self.currencies

    def add(self, money):
        if money.currency in self.currencies:
            self.currencies[money.currency].value += money.value
        else:
            self.currencies[money.currency] = money
        return self

    def sub(self, money):
        if self.currencies[money.currency].value > money.value:
            self.currencies[money.currency].value -= money.value
        else:
            raise NegativeValueException("В кошельке недостаточно средств!")
        return self
