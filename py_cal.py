import math

print("===== SCIENTIFIC CALCULATOR =====")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Square")
print("6. Square Root")
print("7. Sin")
print("8. Cos")
print("9. Tan")
print("10. Cot")
print("11. Cosec")
print("12. Sec")
print("13. Log")
print("14. Radian to Degree")

choice = int(input("Enter your choice: "))

if choice == 1:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result =", a + b)

elif choice == 2:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result =", a - b)

elif choice == 3:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result =", a * b)

elif choice == 4:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    if b != 0:
        print("Result =", a / b)
    else:
        print("Cannot divide by zero")

elif choice == 5:
    a = float(input("Enter number: "))
    print("Square =", a ** 2)

elif choice == 6:
    a = float(input("Enter number: "))
    if a >= 0:
        print("Square Root =", math.sqrt(a))
    else:
        print("Invalid input")

elif choice == 7:
    a = float(input("Enter angle in degrees: "))
    print("Sin =", math.sin(math.radians(a)))

elif choice == 8:
    a = float(input("Enter angle in degrees: "))
    print("Cos =", math.cos(math.radians(a)))

elif choice == 9:
    a = float(input("Enter angle in degrees: "))
    print("Tan =", math.tan(math.radians(a)))

elif choice == 10:
    a = float(input("Enter angle in degrees: "))
    if math.sin(math.radians(a)) != 0:
        print("Cot =", 1 / math.tan(math.radians(a)))
    else:
        print("Cot is undefined")

elif choice == 11:
    a = float(input("Enter angle in degrees: "))
    if math.sin(math.radians(a)) != 0:
        print("Cosec =", 1 / math.sin(math.radians(a)))
    else:
        print("Cosec is undefined")

elif choice == 12:
    a = float(input("Enter angle in degrees: "))
    if math.cos(math.radians(a)) != 0:
        print("Sec =", 1 / math.cos(math.radians(a)))
    else:
        print("Sec is undefined")

elif choice == 13:
    a = float(input("Enter number: "))
    if a > 0:
        print("Log =", math.log10(a))
    else:
        print("Log is undefined")

elif choice == 14:
    a = float(input("Enter angle in radians: "))
    print("Degrees =", math.degrees(a))

else:
    print("Invalid choice")
    