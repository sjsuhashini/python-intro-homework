import csv

csvPath='../data/students.csv'

with open(csvPath, 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(f"{row['name']} : {row['score']}")