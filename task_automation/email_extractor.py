import re

# open and read input file
file = open("input.txt", "r")
text = file.read()
file.close()

# find all email addresses
emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

# write emails to output file
output = open("emails.txt", "w")
for email in emails:
    output.write(email + "\n")
output.close()

print("Email addresses extracted successfully")
