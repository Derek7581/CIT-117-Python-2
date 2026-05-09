# Derek Simons
# Python 2
# Numerology (new and improved, thank you Prof. C) Inheritance - Properties and Decorators
# 5/1/2026

# Reflection -

# Reflection:
# 1.) Share what you like about this assignment:
# Calling my own class is very satisfying once it finally works, it feels like building the frame for a puzzle.

# 2.) Share what you struggled with:
# I struggled with taking it piece by piece, I found myself building off of the code using the class rather than the class itself,
# as it helped me structure the classes and how to code them. Doing one at a time and grouping them up with each other based on what
# they need helped me out a lot. So organization was huge for me on this assignment.

# 3.) Think back to a previous assignment, how could you rewrite it to use Python classes:
# The password validator would have been useful to use a class for each function since there were many if statements that could have been
# put into a function instead which would have made the prompting code way shorter.

# 4.) Share your top 2 things you learned on this assignment:
# Calling functions that I created is a little different from the one that is built into python because they have to be in the same
# file location, it has to be imported by name without the .py which knowing this now will save me the time in the future.

# Another thing I learned is using functions inside another function to reduce redundancy and shorten code. Using the double to single
# function multiple times instead of rewriting saves a lot of time and processing, along with creating the letter to number dictionary

dLtoNDMS = {'a': 1, 'j': 1, 's': 1,
         'b': 2, 'k': 2, 't': 2,
         'c': 3, 'l': 3, 'u': 3,
         'd': 4, 'm': 4, 'v': 4,
         'e': 5, 'n': 5, 'w': 5,
         'f': 6, 'o': 6, 'x': 6,
         'g': 7, 'p': 7, 'y': 7,
         'h': 8, 'q': 8, 'z': 8,
         'i': 9, 'r': 9}

def fConversionDictDMS(sLetterDMS):
    return dLtoNDMS.get(sLetterDMS.lower(), 0)

# Function to convert double-digit to single
def fDoubleToSingleDMS(iNumDMS):
    while iNumDMS > 9:
        iNumDMS = (iNumDMS // 10) + (iNumDMS % 10)
    return iNumDMS

# Create numerology class
class Numerology:

# define init class
    def __init__(self, sNameDMS, iDateOfBirthDMS):
        self.__sNameDMS = sNameDMS
        self.__iBirthdateDMS = iDateOfBirthDMS

# Split dob and identify the day/month/year
        sSplitterDMS = iDateOfBirthDMS.split('-')
        self.__iDayDMS = int(sSplitterDMS[0])
        self.__iMonthDMS = int(sSplitterDMS[1])
        self.__iYearDMS = int(sSplitterDMS[2])

# Create list of vowels for soul/personality
        sVowelsDMS = "aeiou"

# Set soul/personality to 0 for the for loop
        iSoulNumDMS = 0
        iPersonalityNumDMS = 0

# For loop and if statements to add all vowels and consonants using dictionary function
        for sCharDMS in sNameDMS.lower():
            if sCharDMS.isalpha():
                if sCharDMS in sVowelsDMS:
                    iSoulNumDMS += fConversionDictDMS(sCharDMS)
                else:
                    iPersonalityNumDMS += fConversionDictDMS(sCharDMS)

# Assign Soul, Personality, and Power using DoubleToSingle function to return one-digit number
        self.__iSoulNumberDMS = fDoubleToSingleDMS(iSoulNumDMS)
        self.__iPersonalityDMS = fDoubleToSingleDMS(iPersonalityNumDMS)
        self.__iPowerNameDMS = fDoubleToSingleDMS(self.__iSoulNumberDMS + self.__iPersonalityDMS)

# Assign Attitude, LifePath, and Birthday using DateOfBirth and DoubleToSingle function to return one-digit number
        self.__iAttitudeNumberDMS = fDoubleToSingleDMS(self.__iDayDMS + self.__iMonthDMS)
        self.__iLifePathNumberDMS = fDoubleToSingleDMS(self.__iDayDMS + self.__iMonthDMS + self.__iYearDMS)
        self.__iBirthdayDMS = fDoubleToSingleDMS(self.__iDayDMS)

# Change getters and use properties with decorators
    @property
    def fNameDMS(self):
        return self.__sNameDMS
    @property
    def fBirthdateDMS(self):
        return self.__iBirthdateDMS
    @property
    def fPersonalityDMS(self):
        return self.__iPersonalityDMS
    @property
    def fSoulDMS(self):
        return self.__iSoulNumberDMS
    @property
    def fPowerNameDMS(self):
        return self.__iPowerNameDMS
    @property
    def fAttitudeDMS(self):
        return self.__iAttitudeNumberDMS
    @property
    def fLifePathDMS(self):
        return self.__iLifePathNumberDMS
    @property
    def fBirthdayDMS(self):
        return self.__iBirthdayDMS