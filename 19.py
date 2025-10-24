import re
p = input("Enter password: ")
if (re.search("[a-z]", p) and re.search("[A-Z]", p) and re.search("[0-9]", p) and re.search("[$#@]", p) and 6 <= len(p) <= 16):
    print("Valid Password")
else:
    print("Invalid Password")