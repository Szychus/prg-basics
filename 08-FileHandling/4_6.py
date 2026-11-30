file_name = input('Enter the name of the file: ')
with open(file_name, 'r', encoding='utf-8') as file:
    content = file.read()

lines = content.splitlines()
words = content.split()

print('Number of lines:', len(lines))
print('Number of words:', len(words))
print('Number of characters:', len(content))