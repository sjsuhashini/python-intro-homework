
import os
import csv
from datetime import datetime

expensesPath="../data/expenses.csv"
categories= set()
try:
    if os.path.exists(expensesPath):
        with open(expensesPath, 'r') as file:
            expensesRecords = list(csv.DictReader(file))  #list of dictionary containing full expenses record
            categories = sorted(set(record['category'] for record in expensesRecords)) #unique category names stored in a set

            for i, category in enumerate(categories, start=1):
                print(f"{i}. {category}")   #display user choice with number

            inputCategory=input(f"Enter a number from 1 to {len(categories)} to choose a category : ")
            if inputCategory.isdigit():
                inputCategory =int(inputCategory)
                if inputCategory < 1 or inputCategory > len(categories):
                    print(f"Enter a number from 1 to {len(categories)}")
                else:
                        userChoice = categories[inputCategory-1]      #Category name
                        categoryReportFile = userChoice + ".txt"    #Text file to store the category report
                        categoryList = [item for item in expensesRecords if item['category'] == userChoice]    #list of dictionaries for the chosen category
                        total_value = sum(float(item['amount']) for item in categoryList)
                        resultPath=os.path.join("..", "data", categoryReportFile)
                        currentDate = datetime.now()
                        dateString = currentDate.strftime("%B %d, %Y")
                        with open(resultPath, 'w') as file:
                            file.write(f"{userChoice} Expense Report generated on - {dateString}")
                            file.write(f"\nDate      : Amount")
                            for item in categoryList:
                                file.write(f"\n{item['date']} : ${float(item['amount']):.2f}")
                            file.write(f"\n{userChoice} expenses: ${total_value:.2f}")
                        print(f"{categoryReportFile} was generate successfully at {resultPath} ")
            else:
                print("Enter a number from 1 to 4 ")
    
    else:
        print(f"The file {expensesPath} does not exist!")

except Exception as e:
    print(f"An unexpected error occurred: {e}")

