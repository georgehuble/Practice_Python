# Nodata descriptor
class ReadIntX:
    def __set_name__(self, owner, name):
        self.name = "_x"
    def __get__(self, instance, owner):
        return getattr(instance, self.name)

    def __set__(self, instance, value):
        setattr(instance, self.name, value)


# Data descriptor
class Integer:
    @staticmethod
    def verify_coord(coord):
        if not isinstance(coord) != int:
            raise TypeError("Coordinate must be an integer.")

    def __set_name__(self, owner, name):
        self.name = "_" + name

    def __get__(self, instance, owner):
        return getattr(instance, self.name)


class Point3D:
    x = Integer()
    y = Integer()
    z = Integer()
    xr = ReadIntX()

    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z


p = Point3D(1, 2, 3)
p.xr = 5
print(p.xr, p.__dict__)