import math

class Figure:
    def dimension(self): return None
    def perimetr(self): return None
    def square(self): return None
    def squareSurface(self): return None
    def squareBase(self): return None
    def height(self): return None
    def volume(self): return None


class Triangle(Figure):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def dimension(self):
        return 2
    def perimetr(self):
        return self.a + self.b + self.c
    def square(self):
        if (self.a + self.b <= self.c) or (self.a + self.c <= self.b) or (self.b + self.c <= self.a):
            return 0
        p = self.perimetr() / 2
        under_root = p * (p - self.a) * (p - self.b) * (p - self.c)
        if under_root < 0:
            return 0
        return math.sqrt(under_root)
    def volume(self):
        return self.square()

class Rectangle(Figure):
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def dimension(self): return 2
    def perimetr(self): return 2 * (self.a + self.b)
    def square(self): return self.a * self.b
    def volume(self): return self.square()


class Trapeze(Figure):
    def __init__(self, a, b, c, d):
        self.a = a
        self.b = b
        self.c = c
        self.d = d

    def dimension(self):
        return 2

    def perimetr(self):
        return self.a + self.b + self.c + self.d

    def square(self):
        diff = abs(self.a - self.b)
        if diff == 0:
            return 0
        under_root = self.c ** 2 - ((diff ** 2 + self.c ** 2 - self.d ** 2) / (2 * diff)) ** 2
        if under_root < 0:
            return 0

        return ((self.a + self.b) / 2) * math.sqrt(under_root)

    def volume(self):
        return self.square()

class Parallelogram(Figure):
    def __init__(self, a, b, h):
        self.a = a
        self.b = b
        self.h = h

    def dimension(self): return 2
    def perimetr(self): return 2 * (self.a + self.b)
    def square(self): return self.a * self.h
    def volume(self): return self.square()

class Circle(Figure):
    def __init__(self, r):
        self.r = r

    def dimension(self): return 2
    def perimetr(self): return 2 * math.pi * self.r
    def square(self): return math.pi * (self.r ** 2)
    def volume(self): return self.square()



class Ball(Figure):
    def __init__(self, r):
        self.r = r

    def dimension(self): return 3
    def squareSurface(self): return 4 * math.pi * (self.r ** 2)
    def volume(self): return (4/3) * math.pi * (self.r ** 3)

class TriangularPyramid(Triangle):
    def __init__(self, a, h):
        super().__init__(a, a, a)
        self.h = h

    def dimension(self): return 3
    def height(self): return self.h
    def squareBase(self): return super().square()
    def volume(self): return (1/3) * self.squareBase() * self.height()

class QuadrangularPyramid(Rectangle):
    def __init__(self, a, b, h):
        super().__init__(a, b)
        self.h = h

    def dimension(self): return 3
    def height(self): return self.h
    def squareBase(self): return super().square()
    def volume(self): return (1/3) * self.squareBase() * self.height()

class RectangularParallelepiped(Rectangle):
    def __init__(self, a, b, c):
        super().__init__(a, b)
        self.c = c

    def dimension(self): return 3
    def height(self): return self.c
    def squareBase(self): return super().square()
    def volume(self): return self.squareBase() * self.height()

class Cone(Circle):
    def __init__(self, r, h):
        super().__init__(r)
        self.h = h

    def dimension(self): return 3
    def height(self): return self.h
    def squareBase(self): return super().square()
    def volume(self): return (1/3) * self.squareBase() * self.height()

class TriangularPrism(Triangle):
    def __init__(self, a, b, c, h):
        super().__init__(a, b, c)
        self.h = h

    def dimension(self): return 3
    def height(self): return self.h
    def squareBase(self): return super().square()
    def volume(self): return self.squareBase() * self.height()


def find_max_measure_in_file(filename):
    figures_list = []

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                parts = line.strip().split()
                if not parts:
                    continue

                name = parts[0]
                args = [float(x) for x in parts[1:]]

                if name == "Triangle":
                    figures_list.append(Triangle(*args))
                elif name == "Rectangle":
                    figures_list.append(Rectangle(*args))
                elif name == "Trapeze":
                    figures_list.append(Trapeze(*args))
                elif name == "Parallelogram":
                    figures_list.append(Parallelogram(*args))
                elif name == "Circle":
                    figures_list.append(Circle(*args))
                elif name == "Ball":
                    figures_list.append(Ball(*args))
                elif name == "TriangularPyramid":
                    figures_list.append(TriangularPyramid(*args))
                elif name == "QuadrangularPyramid":
                    figures_list.append(QuadrangularPyramid(*args))
                elif name == "RectangularParallelepiped":
                    figures_list.append(RectangularParallelepiped(*args))
                elif name == "Cone":
                    figures_list.append(Cone(*args))
                elif name == "TriangularPrism":
                    figures_list.append(TriangularPrism(*args))

    except FileNotFoundError:
        print(f"Помилка: Файл {filename} не знайдено.")
        return

    if not figures_list:
        print("Список фігур порожній.")
        return

    max_figure = max(figures_list, key=lambda f: f.volume())

    print(f"Аналіз файлу {filename}:")
    print(f"Найбільша міра у фігури: {type(max_figure).__name__}")
    print(f"Її міра: {max_figure.volume():.2f}\n")


find_max_measure_in_file('input01.txt')
find_max_measure_in_file('input02.txt')
find_max_measure_in_file('input03.txt')