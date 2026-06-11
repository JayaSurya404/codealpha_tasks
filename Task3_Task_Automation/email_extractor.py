import re

file = open("sample.txt")

data = file.read()

emails = re.findall(
    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
    data
)

output = open("emails.txt", "w")

for email in emails:
    output.write(email + "\n")

output.close()

print("Emails Extracted Successfully")

for email in emails:
    print(email)