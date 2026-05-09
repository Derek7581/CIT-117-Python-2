# Name - Derek Simons
# Class - Py 2
# Assignment - Code SQL Interaction
# Date - 5/8/2026

# Reflection:

# 1.) Share what you liked about this assignment:

# I liked the combination of everything in this assignment. For the links with the information on the tables, I opened up
# Excel and pasted them there. Then I saved them as csv files and moved it to the folder I keep on my Python files in to open them
# up in this assignment. Then using SQL statements to insert and join tables makes me realize how much I've learned this semester.

# 2.) Share what you struggled with:

# I struggled with the SQL statements, I took the database course last semester, so the terminology is familiar to me,
# but the structure is a little different and getting that down was a challenge for me.

# 3.) In your own words describe how decorations work and how does it help coders write better code:

# Decorations work by adding onto an existing function without changing the source purpose of it. It helps write better code
# because by not changing the purpose it can be used by others in the original way it was intended. Decorators are also useful
# for testing code by creating one decorator to use on many functions to test time to execute for example.

# 4.) In your own words how does the ddl and dml statements work and how you used them:

# DDL (data definition language) statements work by creating/modifying the structure of objects in a database. I used it to
# Create the tables for each csv file and verify if it already exists.
# DML (data manipulation language) is modifying the data existing inside a database. I used it to insert the values inside the
# csv files into the created database and delete the existing records each time it is run to avoid duplication in the code.

# 5.) In your own words describe how the SQL joins work in your code:

# The code uses an inner join to combine tables through identical columns in each. Pay joins Employee through the employeeID
# they have in common. Pay joins social security minimum through the year column they have in common.

# 6.) Share exactly two things you learned on this assignment:

# I learned how to create csv files from scratch through Excel by changing it from save as Excel file to csv in the save
# as section of Excel.

# I also learned the formatting of ddl/dml statements for Python as they differ a bit from the traditional SQL format.

# Import sqlite3 for database and csv to separate the files.
import sqlite3
import csv

# Create main.
def main():

# Create database and cursor for SQL.
    dbConnectionDMS = sqlite3.connect("Retirement.db")
    dbCursorDMS =     dbConnectionDMS.cursor()

# Only create employee table if it does not already exist.
    dbConnectionDMS.execute("CREATE TABLE IF NOT EXISTS Employee(EmployeeID TEXT, Name TEXT)")

# Only create pay table if it does not already exist.
    dbConnectionDMS.execute("CREATE TABLE IF NOT EXISTS Pay(EmployeeID int, year int, Earnings REAL)")

# Only create social security minimum table if it does not already exist.
    dbConnectionDMS.execute("CREATE TABLE IF NOT EXISTS SocialSecurityMinimum(year int, Minimum REAL)")

# Delete rows from previous code executions to avoid data duplication.
    dbCursorDMS.execute("DELETE FROM EMPLOYEE")
    dbCursorDMS.execute("DELETE FROM PAY")
    dbCursorDMS.execute("DELETE FROM SocialSecurityMinimum")

# Open csv files and use csv reader to read data, skip heading and insert the data into SocialSecurityMinimum table.
    with open("SocialSecurityMinimum.csv", "r") as SsMin:
        sReaderDMS = csv.reader(SsMin)
        next(sReaderDMS)
        for row in sReaderDMS:
            dbCursorDMS.execute("INSERT INTO SocialSecurityMinimum VALUES (?,?)", (row[0], row[1]))

# Open csv files and use csv reader to read data, skip heading and insert the data into Pay table.
    with open("Pay.csv", "r") as Pay:
        sReaderDMS = csv.reader(Pay)
        next(sReaderDMS)
        for row in sReaderDMS:
            dbCursorDMS.execute("INSERT INTO Pay VALUES (?,?,?)",(row[0], row[1], row[2]))

# Open csv files and use csv reader to read data, skip heading and insert the data into Employee table.
    with open("Employee.csv", "r") as Emp:
        sReaderDMS = csv.reader(Emp)
        next(sReaderDMS)
        for row in sReaderDMS:
            dbCursorDMS.execute("INSERT INTO Employee VALUES (?,?)",(row[0], row[1]))

# Commit/save all inserted data
    dbConnectionDMS.commit()

# Join tables through inner joins via EmployeeID/Year key and select all data to be outputted when code is executed.
    dbCursorDMS.execute("""SELECT Employee.Name, Pay.Year, Pay.Earnings, SocialSecurityMinimum.Minimum FROM Employee JOIN Pay ON Employee.EmployeeID = Pay.EmployeeID JOIN SocialSecurityMinimum ON Pay.Year = SocialSecurityMinimum.Year""")

# Create output variable for all the database output.
    tOutputDMS = (dbCursorDMS.fetchall())

# Close the connection after all the output is collected inside of variable.
    dbConnectionDMS.close()

# For loop to label each row for code execution
    for row in tOutputDMS:
        sNameDMS = row[0]
        sYearDMS = row[1]
        sEarningsDMS = row[2]
        sMinimumDMS = row[3]

# if statement to determine if employee qualifies that year for their tax retirement and format.
        if sEarningsDMS >= sMinimumDMS:
            print(f"{sNameDMS}, {sYearDMS}, {sEarningsDMS:>9.2f}$, {sMinimumDMS:>12.2f}$, Yes")
        else:
            print(f"{sNameDMS}, {sYearDMS}, {sEarningsDMS:>9.2f}$, {sMinimumDMS:>12.2f}$, No")

main()

