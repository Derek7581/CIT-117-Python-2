# Name - Derek Simons
# Class - Python 2
# Assignment - Numerology
# Date - 4/12/2026

# Reflection:

# 1.) Share what you like about this assignment:
# Calling my own class is very satisfying once it finally works, it feels like building the frame for a puzzle.

# 2.) Share what you struggled with:
# I struggled with taking it piece by piece, I found myself building off of the code using the class rather than the class itself,
# as it helped me structure the classes and how to code them. Doing one at a time and grouping them up with each other based on what
# they need helped me out a lot. So organization was huge for me on this assignment.

# 3.) Think back to a previous assignment, how could you rewrite it to use Python classes:
# The password validator would have been useful to use a class since there were many if statements where each one could have been
# put into a function of a class instead which would have made the prompting code way shorter. Each is() could have all been put into
# a class to call.

# 4.) Share your top 2 things you learned on this assignment:
# Calling functions that I created is a little different from the one that is built into python because they have to be in the same
# file location, it has to be imported by name without the .py which knowing this now will save me the time in the future.

# Another thing I learned is to use functions inside another function to reduce redundancy and shorten code. Using the double to single
# function multiple times instead of rewriting saves a lot of time and processing, along with creating the letter to number dictionary.

# Import Numerology class from other code
from Numerology1 import Numerology

# Import re and datetime for date validation
import re
from datetime import datetime

# Use boolean logic to confirm correct date format
def isValidDateFormat(DateToTest: str) -> bool:
    return bool(re.match(r'^\d{2}[-]\d{2}[-]\d{4}$', DateToTest))

# Make sure user enters '-' for date format for class to function and confirm an actual date
def isValidDate(sDateToTest: str) -> bool:
    sDateToTest = sDateToTest.replace("/","-")
    try:
        datetime.strptime(sDateToTest, "%m-%d-%Y")
        return True
    except ValueError:
        return False

# Create main function.
def main():

# For loop to confirm a user ends a valid name.
    while True:
        sName = input("Client name:")
        if sName == "":
            print("Enter a valid name")
            continue
        else:
            break

# While loop to call date functions, validate date format and an actual date
    while True:
        sDob = input("Enter a Dob (dd-mm-yyyy) or enter to exit:")
        if sDob == "":
            break
        if not isValidDateFormat(sDob):
            print("Enter a valid date format.")
            continue
        if not isValidDate(sDob):
            print("Enter a valid date.")
            continue
        break

# Create objects to use for classes
    Results = Numerology(sName, sDob)
    iSoul = Results.getSoul(sName)
    iPersonality = Results.getPersonality(sName)

# Use said object and compute via numerology class functions
    print(f"Life Path: ", Results.getLifePath(sDob))
    print(f"Birthday: ", Results.getBirthday(sDob))
    print(f"Attitude: ", Results.getAttitude(sDob))
    print(f"Soul: ", Results.getSoul(sName))
    print(f"Personality: ", Results.getPersonality(sName))
    print(f"Power Name: ", Results.getPowerName(iSoul, iPersonality))
# Call main
main()