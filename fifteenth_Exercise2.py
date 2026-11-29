import time # imports the built-in time module
t=time.strftime('%H:%M:%S') # gets current time as a string in Hour:Minute:Second format
print(t)
hour=int(time.strftime('%H')) # extracts the current hour (24-hour format) and converts it to int
print(hour)

if(hour>0 and hour<12): # runs if hour is between 1 AM and 11 AM
    print("Good Morning")

elif(hour>12 and hour<17): # runs if hour is between 1 PM and 4 PM
    print("Good Afternoon")

else: # runs for all other hours (like 12 AM, 12 PM, or 5 PM onwards)
    print("Good Night")
