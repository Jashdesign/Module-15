class Shape:
    def area(self, a=None, b=None):
        if a is not None and b is not None:
            return a * b
        elif a is not None:
            return 3.14 * a * a
        else:
            return 0

    def display(self):
        print("This is the Shape class.")

class Rectangle(Shape):
    def display(self):
        print("This is the Rectangle class.")

shape_obj = Shape()
rect_obj = Rectangle()

print("Area of Circle (radius=5):", shape_obj.area(5))
print("Area of Rectangle (5x10):", shape_obj.area(5, 10))

shape_obj.display()
rect_obj.display()