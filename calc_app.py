# User to enter two numbers
while True:
    try:
        num1 = int(input("Enter first number: "))
        break
    except ValueError:
        print("***Oops! Enter a valid integer.***")

while True:
    try:
        num2 = int(input("Enter second number: "))
        break
    except ValueError:
        print("***Oops! Enter a valid integer.***")

# User to enter math operator
print("Math operators to use: + , - , * , or /")

valid_operators = ["+", "-", "*", "/"]
while True:
    operator = input("Enter math operator: ")
    if operator in valid_operators:
        break
    print("***Oops! Only input operator from selection above.***")

# Display answer
if operator == "+":
    answer = num1 + num2
elif operator == "-":
    answer = num1 - num2
elif operator == "*":
    answer = num1 * num2
elif operator == "/":
    if num2 == 0:
        print("***Cannot divide by zero.***")
        exit()
    answer = num1 / num2
print(f"The answer is {answer}.")

# Save equation in a text file
with open("equations.txt", "a") as f:
    f.write(str(num1) + " " + operator + " " + str(num2) + " = " + str(answer) + "\n") 

# Ask user if he wish to see the equation
valid_answers = ["y", "n"]
while True:
    show_equation = input("Wanna see the equations, Y or N? ").lower()
    if show_equation in valid_answers:
        break
    print("***Oops! Enter Y or N only.")

# Print equations from text file
if show_equation == "y":
    with open("equations.txt", "r") as f:
        for line in f:
            print(line.strip())
else:
    print("End.")