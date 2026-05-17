# Checkpoint Project
# Congratulations on completing the first four chapters of The Legend of Python! Now let's use the skills you've learned (variables, control flow statements, and loops) to build a Python project on your own.
#
# Use the Python Code Editor, Visual Studio Code, or your code editor of choice for this project.
#
# Ruler and our three characters
#
# # Area Calculator
# Create a calculator.py program that calculates the area of one of the following shapes:
#
# Square
# Rectangle
# Triangle
# Circle
# The program should present a menu for the user to choose which shape to calculate, then ask them for the appropriate values (side, length, width, etc.).
#
# Then, it should calculate the area and print it out.
#
# Here are the area equations for each shape:
#
# Shape	Equation
# Square	area=side
# 2
#
# Rectangle	area=length∗width
# Triangle	area=(height∗base)/2
# Circle	area=π∗radius
# 2
#
# Note: For pi π in the area of a circle, feel free to either use 3.14 or import the math module to use the math.pi variable.
#
# The output should look something like this:
#
# ==================
# Area Calculator 📐
# ==================
#
# 1) Triangle
# 2) Rectangle
# 3) Square
# 4) Circle
# 5) Quit
#
# Which shape: 1
#
# Base: 5
# Height: 6
#
# The area is 15
#
# # Submit Your Project
# All done? Click the button below to fill out the form. We’ll take it from there and get back to you with feedback and your results.⛳️
import math

print("************AREA CALCULATOR************")
print("1) Triangle")
print("2) Rectangle")
print("3) Square")
print("4) Circle")
print("5) Quit")
user_input = int(input("Which shape do you want to calculate?: "))

if user_input == 1:
    user_base = float(input("What is the base: "))
    user_height = float(input("What is the height: "))
    area_triangle = (user_height * user_base) / 2
    print("The triangle's area is:", area_triangle)

elif user_input == 2:
    user_length = float(input("What is the length: "))
    user_width = float(input("What is the width: "))
    area_rec = (user_length * user_width)
    print("The rectangle's area is:", area_rec)

elif user_input == 3:
    user_side = float(input("What is the side:"))
    area_square = user_side ** 2
    print("The square's area is:", area_square)

elif user_input == 4:
    user_radius = float(input("What is the radius: "))
    # user_width = int(input("What is the width: "))
    area_circle = (math.pi * (user_radius ** 2))
    print("The circle's area is:", round(area_circle, 3))

elif user_input == 5:
    print("Goodbye!")
else:
    print("Invalid choice")
