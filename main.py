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

def print_highest_mark(marks):
    print((max(marks)))


def highest_mark(marks):
    return max(marks)


marks = [45,34.75,67]

print_highest_mark(marks)
returnvalue = highest_mark(marks)
print(returnvalue)