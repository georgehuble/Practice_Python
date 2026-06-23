from typing import Any, TypeAlias

JSON: TypeAlias = dict[str, Any]


class Name:
    def verify(self, value):
        if not isinstance(value, str):
            raise TypeError("Значение должно быть строкой!")

    def __set_name__(self, owner, name: str):
        self.name = name

    def __get__(self, instance, owner: str):
        return instance.payload[self.name]

    def __set__(self, instance, value: str):
        self.verify(value)
        instance.payload[self.name] = value


class Slug(Name):
    def verify(self, value):
        super().verify(value)
        if " " in value:
            raise ValueError("Значение не должно содержать пробелов!")


class Href(Name):
    def verify(self, value):
        super().verify(value)
        is_absolute = value.startswith("http://") or value.startswith("https://")
        is_relative = value.startswith("/") or value.startswith("#")
        if not (is_absolute or is_relative):
            raise ValueError("Неверный формат URL")


class Model:
    name = Name()
    slug = Slug()
    href = Href()

    def __init__(self, payload: JSON):
        self.payload = payload


class Field:
    def __init__(self, path: str):
        self.path = path

    def __get__(self, instance, owner):
        keys = self.path.split(".")
        result = instance.payload
        for key in keys:
            try:
                result = result[key]
            except KeyError:
                return None
        return result

    def __set__(self, instance, value):
        keys = self.path.split(".")
        result = instance.payload
        for key in keys[:-1]:
            try:
                result = result[key]
            except KeyError:
                return None
        result[keys[-1]] = value


m = Model({"name": "Лёха", "slug": "anapa.com", "href": "http://..."})
m.name = "игорь"
m.slug = "anapa.com"
m.href = "http://C/My Documents/"
print(m.name)
print(m.slug)
print(m.href)
