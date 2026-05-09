# Name - Derek Simons
# Class - Python 2
# Assignment - Lists and Real Estate Analyzer Using Files
# Date - 03/23/2026

# 1.) Share what you like about this assignment.

#   I enjoyed splitting the data with the csv reader. It is a very useful way to
#   store and separate data because the commas as delimiters makes it easy to parse.

# 2.) Share what you struggled with.

#   I struggled with the dictionaries the most I'd say. At first, I was trying to use
#   the values from the 'v' list, not realizing it doesn't work because of the append() so I had
#   to make another set of entries with list indexing again but without appending to add them all for the summaries.

# 3.) Which approach did you use to import the data and why did you choose it?

#   I used the built-in functions of importing csv and using csv.reader to separate it because it
#   was built specifically for it requiring less coding than without it.

# 4.) How many dictionaries did you use for this assignment?

#   I used 3 dictionaries for this assignment, one for each summary.

# 5.) Share two things you learned about this assignment:

#       1: I learned more about csv files in general, and how useful
#       they are for filtering/separating data.

#       2: I also learned that the file downloaded for this assignment
#       had to be at the same PATH as my PyCharm projects. Looking back now
#       that should not have been as much of a road block as it was, but
#       now I know for next time. :p

# Import csv to read/parse file data.
import csv

# Create function to output each record in one list and skip first heading record.
def fGetDataInputDMS(filename="RealEstateData.csv"):
    sRecordsDMS = []
    with open("RealEstateData.csv", "r") as file:
        csv_reader = csv.reader(file)
        next(csv_reader)
        for row in csv_reader:
            sRecordsDMS.append(row[1:])
        return sRecordsDMS

# Create function that sorts list to find median. Check if there is even or odd amount of entries.
def fGetMedianDMS(lRecordListDMS):
    sSortedRecordListDMS = sorted(lRecordListDMS)
    i = len(sSortedRecordListDMS)
    fMiddleDMS = i // 2
    if i % 2 == 1:
        fMedianDMS = float(sSortedRecordListDMS[fMiddleDMS])
    else:
        fMedianDMS = (float(sSortedRecordListDMS[fMiddleDMS - 1]) + float(sSortedRecordListDMS[fMiddleDMS])) / 2.0
    return fMedianDMS

def main():

# Use GetData function for code.
    csvDataDMS = fGetDataInputDMS()

# Create empty list for each group of values needed.
    sCityDMS = []
    sPropertyTypeDMS = []
    sZipCodeDMS = []
    fPriceDMS = []

# Use a for loop to extract column of data needed from each row via append().
    for v in csvDataDMS:
        sCityDMS.append(v[0])
        sPropertyTypeDMS.append(v[6])
        sZipCodeDMS.append(v[1])
        fPriceDMS.append(float(v[7]))

# Use Python functions + median function to calculate the price list.
    iMinDMS = min(fPriceDMS)
    iMaxDMS = max(fPriceDMS)
    iSumDMS = sum(fPriceDMS)
    fAverageDMS = iSumDMS / len(fPriceDMS)
    fMedianDMS = fGetMedianDMS(fPriceDMS)

# Create empty dictionaries for summaries.
    dSummaryTypeDMS = {}
    dSummaryZipDMS = {}
    dSummaryCityDMS = {}

# For loop to gather each column of data for summary without appending.
    for v in csvDataDMS:
        lCityDMS = (v[0])
        lPropertyTypeDMS = (v[6])
        lZipCodeDMS = (v[1])
        lPriceDMS = (float(v[7]))

# If statements to have specific entry for dictionary key, then adding for each price value in list.
        if lPropertyTypeDMS not in dSummaryTypeDMS:
            dSummaryTypeDMS[lPropertyTypeDMS] = 0
        dSummaryTypeDMS[lPropertyTypeDMS] += lPriceDMS

        if lZipCodeDMS not in dSummaryZipDMS:
            dSummaryZipDMS[lZipCodeDMS] = 0
        dSummaryZipDMS[lZipCodeDMS] += lPriceDMS

        if lCityDMS not in dSummaryCityDMS:
            dSummaryCityDMS[lCityDMS] = 0
        dSummaryCityDMS[lCityDMS] += lPriceDMS


# Print out the calculated functions of the price list.
    print(f"{'Minimum':<8} | {iMinDMS:>14,.2f}$")
    print(f"{'Maximum':<8} | {iMaxDMS:>14,.2f}$")
    print(f"{'Sum':<8} | {iSumDMS:>14,.2f}$")
    print(f"{'Average':<8} | {fAverageDMS:>14,.2f}$")
    print(f"{'Median':<8} | {fMedianDMS:>14,.2f}$\n")

# Use for loop to print out dictionary pairs for summaries.
    print("Summary by zip code:")
    for key, value in dSummaryZipDMS.items():
        print(f"{key:<6}| {value:>13,.2f}$")
    print("\nSummary by property type:")
    for key, value in dSummaryTypeDMS.items():
        print(f"{key:<13}| {value:>13,.2f}$")
    print("\nSummary by city:")
    for key, value in dSummaryCityDMS.items():
        print(f"{key:<16}| {value:>13,.2f}$")


main()

