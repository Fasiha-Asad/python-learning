#Strings are immutable so we cannot change them in place, only make a new string or reassign the variable
#String method: They operate on an existing string and return a new string 
a="Fasiha hjjh Fasiha"
b="Fasihaaa#####"
print(len(a)) # prints length of string a (18)
print(a.upper()) # converts all letters to uppercase
print(a.lower()) # converts all letters to lowercase
print(b.rstrip("#")) # removes trailing '#' characters from the right end
print(a.replace("Fasiha","Cutie")) # replaces "Fasiha" with "Cutie" in a new string
print(a.split(" ")) # splits string into a list wherever there is a space
blog="intoduction to js"
print(blog.capitalize()) # capitalizes only the first letter of the string
print(len(blog)) # prints original length of blog (17)
print(len(blog.center(50))) # pads with spaces to center in width 50, so length becomes 50
print(a.count("Fasiha")) # counts how many times "Fasiha" appears in a (2)
print(blog.endswith("js")) # checks if blog ends with "js" -> True (startswith checks the start)
print(blog.endswith("to",4,14)) #startswith # checks if slice from index 4 to 13 ends with "to" -> True
print(blog.find("js")) # returns starting index of "js", or -1 if not found
print(blog.find("jsbn")) # returns -1 because "jsbn" is not in blog
#print(blog.index("jsbv")) # commented out because index() throws ValueError when not found
blog1="intoductiontojs"
print(blog1.isalnum()) # True if all chars are letters or numbers and non-empty
blog2="intoductiontojs78"
print(blog2.isalpha()) # False because it has digits (78), not only alphabets
print(blog.islower()) #isupper # True if all cased letters are lowercase (isupper checks uppercase)
blog3="intoductiontojs\n"
print(blog3.isprintable()) # False because \n is a newline character, not printable
blog4= "  "
print(blog4.isspace()) # True because string only has whitespace
blog5="Hello Fasiha"
print(blog5.istitle()) # True because each word starts with a capital letter
blog5="Hello fasiha"
print(blog5.istitle()) # False because "fasiha" starts with lowercase 'f'
print(blog5.swapcase()) # flips uppercase to lowercase and lowercase to uppercase
print(blog5.title()) # capitalizes the first letter of every word