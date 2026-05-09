# Derek Simons
# Python 2
# Numerology Use Inheritance - Properties and Decorators
# 5/1/2026

# Reflection -

# Share what you like about this assignment.
# I like how real this assignment felt because in the real world, you spend a lot of time coding off of what already
# exists. Learning how to decorate existing functions and using properties will prove useful in the work force.

# Share what you struggled with.
# I struggled a lot with the overall structure of the code, the addition of the LifePathDescription was the easiest part
# for me. But changing the existing code into properties and coding it correctly was the part I struggled most with. Like
# I had a recursion loop when the life path function kept calling itself that happened over a thousand times before
# cancelling the execution, I struggled with what each code needed in the parameters for a while as well.

# In your own words describe how decorations work and how does it help coders write better code.
# Decorators work by creating a function to have for another or multiple other functions without actually having it be
# a part of it, but by calling it with a @ symbol when needing it for another function. This is useful for making better
# code because it helps coders use a code or maybe test one without including that extra piece (the decorator) as part of it.
# This makes it easier for others to use it in case that do not want to incorporate that decorator.

# Share your top two things you learned from this assignment.
# 1.) I learned how properties are useful when using a class in your own way by modifying the source code without changing it.
# I can see this being used a lot in the industry.
# 2.) I also learned more on how decorators work and how they can be used similarly to properties where instead of
# modifying a class, they can modify the functions already made which again is some very useful stuff.

# Import Numerology class from other code
from  NumerologyLifePathDetails import Inheritance

# Import re and datetime for date validation
import re
from datetime import datetime

# Use boolean logic to confirm correct date format
def fIsValidDateFormatDMS(pDateToTestDMS: str) -> bool:
    return bool(re.match(r'^\d{2}[-]\d{2}[-]\d{4}$', pDateToTestDMS))

# Make sure user enters '-' for date format for class to function and confirm an actual date
def fIsValidDateDMS(pDateToTestDMS: str) -> bool:
    pDateToTestDMS = pDateToTestDMS.replace("/","-")
    try:
        datetime.strptime(pDateToTestDMS, "%m-%d-%Y")
        return True
    except ValueError:
        return False

# Create main function.
def main():

# For loop to confirm a user ends a valid name.
    while True:
        sNameDMS = input("Client name:")
        if sNameDMS == "":
            print("Enter a valid name")
            continue
        else:
            break

# While loop to call date functions, validate date format and an actual date
    while True:
        iDateOfBirthDMS = input("Enter a Dob (mm-dd-yyyy) or enter to exit:")
        if iDateOfBirthDMS == "":
            break
        if not fIsValidDateFormatDMS(iDateOfBirthDMS):
            print("Enter a valid date format.")
            continue
        if not fIsValidDateDMS(iDateOfBirthDMS):
            print("Enter a valid date.")
            continue
        break

# Create objects to use for classes from inheritance
    sResultsDMS = Inheritance(sNameDMS, iDateOfBirthDMS)

# Use said object and compute via numerology inheritance properties
    print(f"Name: ", sResultsDMS.fNameDMS)
    print(f"Birthdate: ", sResultsDMS.fBirthdateDMS)
    print(f"Life Path: ", sResultsDMS.fLifePathDMS)
    print(f"Birthday: ", sResultsDMS.fBirthdayDMS)
    print(f"Attitude: ", sResultsDMS.fAttitudeDMS)
    print(f"Soul: ", sResultsDMS.fSoulDMS)
    print(f"Personality: ", sResultsDMS.fPersonalityDMS)
    print(f"Power Name: ", sResultsDMS.fPowerNameDMS)
    print(f"Life path Details:", sResultsDMS.fLifePathDescriptionDMS)

# Call main
main()