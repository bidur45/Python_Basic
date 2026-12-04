# print("Hello world")
# print("one","two","three")
# print("one","two",sep = "-")
# print("hello", end="!")      


#age = int(input("Enter your age: "))
#height = float(input("Height in metres: "))
#print(age, height)


#Exercise no 2
# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))
# sum =  num1 + num2
# product = num1 * num2
# print(f"The sum of two number is {sum:.3f}")

# print(f"The product of two number is {product:2f}")
  

#Exercise no 3
# height = float(input("Enter your height in m: "))
# weight = float(input("Enter your weight in kg: "))


# BMI = weight / (height ** 2)

# print(f"Your BMI is: {BMI:.2f}") 
  


#Exercise no 4 functions

# def print_highest_mark(marks):
#     print((max(marks)))


# def highest_mark(marks):
#     return max(marks)


# marks = [45,34.75,67]

# print_highest_mark(marks)
# returnvalue = highest_mark(marks)
# print(returnvalue)



#Exercise no 5
# String operations
# greeting = "Hello World!"

# print(greeting.upper())
# print(greeting.lower())
# print(greeting.replace("World", "Python"))
# print(len(greeting))
# print(greeting.capitalize())
# print(greeting.split(" "))
 
#Exercise no 6
# Get user's first and last name
# def welcome_user():

#     # Ask for first and last name
#     full_name = input("Enter first & last name separated by single space: ")

#     # Find the position of the space
#     separator_position = full_name.find(" ")

#     # Extract and capitalize both names
#     given_name = full_name[:separator_position].capitalize()
#     family_name = full_name[separator_position + 1:].capitalize()

#     # Display the greeting
#     print(f"Hi {given_name} {family_name}")


# welcome_user()


#Exercise no 7
# Calculate the square of a number
# def calculate_square(value):
#     return value * value

# square_result = calculate_square(5)
# print("The square of 5 is:", square_result)


#Exercise no 8
# Convert Celsius to Fahrenheit
# def convert_to_fahrenheit(celsius):
#     fahrenheit_value = (9/5) * celsius + 32
#     return fahrenheit_value

# celsius_temperature = 25
# fahrenheit_temperature = convert_to_fahrenheit(celsius_temperature)
# print("The temperature in Fahrenheit is:", fahrenheit_temperature)




#Exercise no 8 convert celsius to Fahrenheit and Fahrenheit to celsuius 




# Temperature Converter

# Temperature Converter

# Ask the user to enter a temperature
user_input = input("Enter temperature in F51 or C11): ")

# Check whether the input is valid
if len(user_input) < 2:
    print("Invalid input")

else:
    # Get the temperature type and value
    temperature_type = user_input[0]
    temperature = float(user_input[1:])

    # Convert Fahrenheit to Celsius
    if temperature_type == "F":
        celsius = (temperature - 32) * 5 / 9
        print(f"{user_input} degrees Fahrenheit is converted to {celsius:.2f} degrees Celsius")

    # Convert Celsius to Fahrenheit
    elif temperature_type == "C":
        fahrenheit = (temperature * 9 / 5) + 32
        print(f"{user_input} degrees Celsius is converted to {fahrenheit:.2f} degrees Fahrenheit")

    # Handle incorrect prefix
    else:
        print("Invalid Prefix")

