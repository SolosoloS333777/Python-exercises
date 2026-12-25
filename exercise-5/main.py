#***************************************
#First programme
#***************************************
num = int(input("Enter positive number: "))

if num < 0:
    print("You should input positive number.")
else:
    factorial = 1

    for i in range(1, num + 1):
        factorial *= i

    print(factorial)




#**************************************
#Same programe using while loop - bit better modification
#**************************************
# while True:
#     print("Enter -1 to stop the programme, otherwise,")
#     try:
#         num=int(input("Enter a number and I will find its factorial: "))
#         if num==-1:
#             break
#         elif num>=0:
#             factorial=1
#         else:
#             print("Positive integers only!")
#             continue
    
#         while num>0:
#             factorial *=num
#             num -=1
#         print(factorial)
#     except:
#         print("Please enter positive integer only!")
  
# print("End of the programme.")
#***************************************
#Second programme
#***************************************
print()
for i in range(1,10):
    for j in range (1,10):
        print(f"{i} * {j} = {i*j}")
    print()

#***************************************
#Third programme
#***************************************

cost=50
print("You should pay 50 lari.")
print("Pay 5, 10 or 20 lari in each try.")
change=0
while cost>0:
    try:
        pay=int(input("Input how much money you will pay now: "))
    except:
        print("Please enter integer, valid numbers!")
    else:
        if pay!= 5 and pay !=10 and pay!=20:
            print("Pease enter only a valid amount of money.")
            continue
        else:
            cost-=pay
            
        if cost<0:
            change=-(cost)
            cost=0
            
        print(f"cost is {cost}")

print(f"Your change is {change}")
