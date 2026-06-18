# смотри это видео много раз https://youtu.be/ACqsYPbgePk
from enum import verify
from typing import Any, TypeAlias

JSON: TypeAlias = dict[str, Any]


class Name:
    @staticmethod
    def verify_name(name):
        if type(name) != str:
            raise TypeError("Имя должно быть строкой")

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, instance, owner):
        return instance.payload[self.name]

    def __set__(self, instance, value):
        self.verify_name(value)
        instance.payload[self.name] = value


class Slug:
    @staticmethod
    def verify_name(name):
        if type(name) != str:
            raise TypeError("Записи, используемые в URL-адресах должны быть строкой")

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, instance, owner):
        return instance.payload[self.name]

    def __set__(self, instance, value):
        self.verify_name(value)
        instance.payload[self.name] = value


class Href:
    @staticmethod
    def verify_name(name):
        if type(name) != str:
            raise TypeError("Hypertext reference должен быть строкой")

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, instance, owner):
        return instance.payload[self.name]

    def __set__(self, instance, value):
        self.verify_name(value)
        instance.payload[self.name] = value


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
            except KeyError: return None
        return result

    def __set__(self, instance, value):
        keys = self.path.split(".")
        result = instance.payload
        for key in keys[:-1]:
            try:
                result = result[key]
            except KeyError: return None
        result[keys[-1]] = value


m = Model({"name": "Лёха", "slug": "anapa.com/", "href": "http://..."})
print(m.name)
print(m.slug)
print(m.href)
