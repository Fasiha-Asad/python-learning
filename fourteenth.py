age=int(input("Enter your age:")) # takes age as an integer from user
print("Your age is:",age)
#print(age<18) # comparison operators return True or False
#print(age<=18)
#print(age==18)
#print(age!=18)
if(age>18): # runs if age is greater than 18
    print("You can drive")

else: # runs if age is 18 or less
    print("You cannot")
    print("yhh") # indented so it also belongs to the else block

appleprice=210
budget=200
if(appleprice<=budget): # 210 <= 200 is False, so if block is skipped
    print("She add 1kg apples to the cart ")
else: # runs because appleprice is greater than budget
    print("She do not add 1kg apples to the cart ")

appleprice=210
budget=200
if(appleprice-budget>50): # 210 - 200 = 10, which is not > 50 (False)
    print("She add 1kg apples to the cart ")
elif(appleprice-budget>5): # 10 > 5 is True, so this block runs
    print("She also add 1kg apples to the cart ")
else: # skipped because elif was True
    print("She do not add 1kg apples to the cart ")

num=int(input("Enter num:"))
print("Num is:",num)
if(num>0): # checks if number is greater than 0
    print("Num is positive")

elif(num==0): # checks if number is equal to 0
    print("Num is zero")

else: # runs if number is less than 0
    print("Num is negative")

print("Nested:")

num=18
if(num<0): # False because 18 is not less than 0
    print("Num is negative")
elif(num>0): # True because 18 > 0, enters nested if-elif-else
    if(num<=10): # False (18 is not <= 10)
        print("Number is between 1----10")
    elif(num>10 and num<=20): # True because 18 is between 11 and 20
        print("Number is between 11----20")
    else:
        print("Number is greater than 20")
else: # runs only if num is 0
    print("Number is zero")
