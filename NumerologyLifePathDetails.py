# Derek Simons
# Python 2
# Numerology (new and improved, thank you Prof. C) Inheritance LifePathDetails - Properties and Decorators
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

# Assign Soul, Personality, and Power using output of for loop and DoubleToSingle function to return one-digit number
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

# Create child class inheritance, after using Numerology init to allow all numerology calculations
class Inheritance(Numerology):
    def __init__(self, sNameDMS, iDateOfBirthDMS):
        Numerology.__init__(self, sNameDMS, iDateOfBirthDMS)


# Dictionary for LifePathDescription to evaluate which number gets which description.
    dLifePathDictDMS = {'1': "The Independent: Wants to work/think for themselves.",
                    '2': "The Mediator: Avoids conflict and wants love and harmony.",
                    '3': "The Performer: Likes music, art and to perform or get attention.",
                    '4': "The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful.",
                    '5': "The Adventurer: Likes to travel and meet others, often an extrovert.",
                    '6': "The Inner Child: Is meant to be a parent and/or one that is young at heart.",
                    '7': "The Naturalist: Enjoy nature and water and alternative life paths, open to spirituality.",
                    '8': "The Executive: Gravitates to money and power.",
                    '9': "The Humanitarian: Helps others and/or experiences pain and learns the hard way." }

# Decorator for life path function to add a life path description.
    @property
    def fLifePathDescriptionDMS(self):
        return self.dLifePathDictDMS.get(str(self.fLifePathDMS))