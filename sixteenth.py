x=int(input("Enter num:")) # takes a number from user and converts it to int (keep variable name 'x' matching below)
match x: # starts match-case (like switch in other languages) to check value of x
    case 0: # runs if x is 0
        print("x is 0")

    case 4 if x==6: # checks 4 first, then extra condition x==6 (never true together)
        print("case is 4")

    case _ if x>0: # '_' is wildcard for anything else, runs if x is greater than 0
        print(x)