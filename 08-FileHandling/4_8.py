import re
with open('files.txt', 'r', encoding='utf-8') as file:
    for line in file:
        line = line.strip()  # remove leading/trailing whitespace
        if re.search(r'\[a-zA-z0-9]{4}$', line):
            print(line)