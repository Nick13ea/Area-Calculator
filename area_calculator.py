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
