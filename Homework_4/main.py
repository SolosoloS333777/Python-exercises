#First Programme: BMI Calculator
try:
    weight=float(input("Enter your weight: "))
    height=float(input("Enter your height: "))
except:
    print("Please keep in mind that enter only positive numbers")
else:
    if weight <= 0 or height <= 0:
        print("Please enter only positive numbers.")
    else:
        bmi = weight/(height**2)
        if bmi<19:
            print("You are Underweight.")
        elif 19<= bmi<25:
            print("You are Normalweight.")
        else: 
            print("You are Overweight.")
finally:
    print("I hope you've done everything corectly!")


#2-nd Programme. Callculator:
try:
    a=float(input("Enter first number: "))
    b= float(input("Enter Second number: "))
    op=input("Please, Enter arithmetic opperator(+,-,*,/,%,// or **), too: ")
except:
    print("Please write correctly number, where needed. and correct opperation <3.")
    
else:
    if op=="+":
        print("answer:", a+b)
    elif op=="-":
        print("Answer:", a-b)
    elif op=="/":
        try:
            print("answer:", a/b)
        except:
            print("If second number is 0 please don't use any division.")
    elif op=="*":
        print("answer:", a*b)
    elif op=="**":
        print("answer:", a**b)
    elif op=="//":
        try:
            print("answer:", a//b)
        except ZeroDivisionError:
            print("Cannot divide by zero!")
    elif op=="%":
        try:
            print("answer:", a%b)
        except:
            print("If second number is 0 please don't use any division.")
    else:
        print("Please enter valid operator next time.")
finally:
    print("I hope you liked my calculator!")

# 3-rd programme
try:
    x=int(input("Enter first number: "))
    y=int(input("Enter second number: "))
    z=int(input("Enter third number: "))
except:
    print("Please write it correctly, only numbers")
else:
    if x==y or x==z or z==y:
        print("Please write all different numbers!")
    else:
        if x>y and x>z:
            print("Maximum number is first one:", x)
        elif z>y and z>x:
            print("Maximum number is third one:", z) 
        elif y>x and y>z:
            print("Maximum numbwr is second one:", y)