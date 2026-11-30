file_name = 'it_company.csv'

with open(file_name, 'r', encoding='utf-8') as file:
    line_count = 0
    for line in file:
        print(line.strip())
        line_count += 1

        if line_count == 5:
            input('Press Enter to continue...')
            line_count = 0