import re

text = input("Enter a string: ")
# pattern to find email addresses
vowels = re.findall(r'[aeiouAEIOU]', text)

print (f"Number of vowels in the string: {len(vowels)}")