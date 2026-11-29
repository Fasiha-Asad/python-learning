#Strings
#write in double quotes also in single quotes
name="Fasiha"
friend="Malaika"
anotherfriend='Aleena'
print("Hello, "+name) # joins "Hello, " with the name variable
apple="My name \"is Fasiha" # \" lets us use a double quote inside double quotes
print(apple)
apple1='My nameee "is Fasiha' # single quotes allow double quotes inside easily
print(apple1)
app='''Hello
Hi
Fasiha 
girl''' # triple quotes are used for multi-line strings
print (app)
#In python string is like an array of charaters
print(name[0]) # prints the first letter 'F' (index starts at 0)
#print(name[6]) Throws an error because nothing at index 6

print("Lets use a for loop")
for character in app:
    print(character) # prints each character of the string one by one