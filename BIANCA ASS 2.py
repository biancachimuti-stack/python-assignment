# Base class Vehicle
class Vehicle:
    def __init__(self, name):
        self.name = name

    def move(self):
        return f"The {self.name} is moving."


# Subclass Car inherits from Vehicle
class Car(Vehicle):
    def __init__(self, name, brand):
        super().__init__(name)  # Initialize the base class
        self.brand = brand

    # Override the move() method for Car
    def move(self):
        return f"The {self.brand} car is driving on the road."


# Subclass Bike inherits from Vehicle
class Bike(Vehicle):
    def __init__(self, name, type_of_bike):
        super().__init__(name)  # Initialize the base class
        self.type_of_bike = type_of_bike

    # Override the move() method for Bike
    def move(self):
        return f"The {self.type_of_bike} bike is pedaling on the trail."


# Create instances of Car and Bike
my_car = Car("car", "Toyota")
my_bike = Bike("bike", "Mountain")

# Demonstrate polymorphism by calling move() on both
print(my_car.move())  # Output: The Toyota car is driving on the road.
print(my_bike.move())  # Output: The Mountain bike is pedaling on the trail.


#QUESTION 2
import math
from abc import ABC, abstractmethod


# Base class Shape (abstract class)
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


# Subclass Circle
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    # Override the area() method for Circle
    def area(self):
        return math.pi * (self.radius ** 2)


# Subclass Rectangle
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    # Override the area() method for Rectangle
    def area(self):
        return self.width * self.height


# Function to calculate the total area of a list of shapes
def total_area(shapes):
    total = 0
    for shape in shapes:
        total += shape.area()
    return total


# Example usage
circle = Circle(5)
rectangle = Rectangle(4, 6)

# List of different shapes
shapes_list = [circle, rectangle]

# Calculate the total area
print(f"Total area of all shapes: {total_area(shapes_list):.2f}")


#QUESTION 3
# Base class Shape
class Shape:
    def __init__(self, name):
        self.name = name  # Initialize name of the shape
        print(f"Initializing Shape: {self.name}")

    def calculate_area(self):
        # Base class method (doesn't do much here, just a placeholder)
        pass


# Derived class Rectangle
class Rectangle(Shape):
    def __init__(self, name, width, height):
        # Call the base class constructor using super()
        super().__init__(name)  # This initializes the 'name' from Shape class
        self.width = width
        self.height = height
        print(f"Rectangle initialized with width={self.width} and height={self.height}")

    def calculate_area(self):
        # Now calculate the area of the rectangle
        area = self.width * self.height
        return area


# Example usage
rectangle = Rectangle("Rectangle", 4, 6)

# Calculate the area
print(f"Area of the rectangle: {rectangle.calculate_area()}")


#QUESTION 4
# Base class Animal (optional for demonstration, could be avoided if we want direct classes)
class Animal:
    def make_sound(self):
        pass  # Just a placeholder, not implemented in the base class

# Dog class implementing make_sound method
class Dog(Animal):
    def make_sound(self):
        return "Woof!"

# Cat class implementing make_sound method
class Cat(Animal):
    def make_sound(self):
        return "Meow!"

# Function that processes the sound of any object with a make_sound method
def process_sound(sound_object):
    print(f"Processing sound: {sound_object.make_sound()}")

# Example usage
dog = Dog()
cat = Cat()

# Process sounds without needing to know the specific type of object
process_sound(dog)  # Output: Processing sound: Woof!
process_sound(cat)  # Output: Processing sound: Meow!


#QUESTION 5
from abc import ABC, abstractmethod


# Abstract base class FileHandler
class FileHandler(ABC):

    @abstractmethod
    def read(self):
        """Read data from a file."""
        pass

    @abstractmethod
    def write(self, data):
        """Write data to a file."""
        pass


# Concrete class TextFileHandler
class TextFileHandler(FileHandler):
    def __init__(self, filename):
        self.filename = filename

    def read(self):
        """Read data from a text file."""
        with open(self.filename, 'r') as file:
            return file.read()

    def write(self, data):
        """Write data to a text file."""
        with open(self.filename, 'w') as file:
            file.write(data)


# Concrete class BinaryFileHandler
class BinaryFileHandler(FileHandler):
    def __init__(self, filename):
        self.filename = filename

    def read(self):
        """Read data from a binary file."""
        with open(self.filename, 'rb') as file:
            return file.read()

    def write(self, data):
        """Write data to a binary file."""
        with open(self.filename, 'wb') as file:
            file.write(data)


# Example usage
# Text file handler
text_handler = TextFileHandler("example.txt")
text_handler.write("This is a text file.")
print("Text file content:", text_handler.read())

# Binary file handler (writing bytes)
binary_handler = BinaryFileHandler("example.bin")
binary_handler.write(b'\x00\x01\x02\x03')
print("Binary file content:", binary_handler.read())


