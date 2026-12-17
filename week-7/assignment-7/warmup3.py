""" Print your current working directory using os.getcwd().
Check whether ../data/expenses.csv exists using os.path.exists(). Print "expenses.csv found." or "expenses.csv not found." accordingly.
Use os.path.join() to build the path "../data/expenses.csv" from its parts ("..", "data", "expenses.csv") and print the result. You'll use this same pattern in the mini-project. """

import os

print(f"Current directory : {os.getcwd()}")
if(os.path.exists("../data/expenses.csv")):
    print("The file expenses.csv found.")
else:
    print("The file expenses.csv not found.")
resultPath=os.path.join("..", "data", "expenses.csv")
print("This is the path generated using os.path.join function ", resultPath)
