import csv

print ("GRAPHIC DESGINERS")
print ("-----------------")

with open('it_company.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file)
    for row in reader:
        if len(row) > 2 and row[2].strip().lower() == 'graphic designer':
            print(f"{row[0]} {row[1]} - {row[2]}")