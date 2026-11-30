import csv

with open('clothing.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file)
    for row in reader:
        price = float(row[2])
        stock = int(row[3])
        if price < 60 and stock < 40:
            print(', '.join(row.values()))