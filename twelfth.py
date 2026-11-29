#String Slicing
name="Fasiha,Asad"
print(len(name)) # prints total characters in name, which is 11
print(name[0:6]) # getting index 0 to 5 (stops before 6), gives "Fasiha"
print(name[:3]) # starts from 0 by default up to index 2, gives "Fas"
print(name[:]) # prints the whole string from start to end
print(name[0:-8]) # 11 - 8 = 3, so same as name[0:3], gives "Fas"
print(name[-2:-5]) # 11 - 2 = 9 and 11 - 5 = 6, so 9:6 goes backwards and prints a blank line(empty string)
print(name[-5:-2]) # 11 - 5 = 6 to 11 - 2 = 9 (indices 6 to 8), gives ",As"
fruit="Mango"
len1=len(fruit) # gets length of "Mango", which is 5
print("Fruit",len1,"Length") # prints "Fruit 5 Length"