import getpass
import re

password = getpass.getpass("enter you password:")

# print("your password is:", password) <-- you can uncomment this line if ypu want to see the password you entered.

length = len(password)


# if length < 8:
#     print("password is too short")
# elif length < 12:
#     print("password is medium")
# elif length < 16:
#     print("password is strong")
# else:
#     print("password is very strong can you remember it")


has_lowercase = bool(re.search(r'[a-z]', password))
has_uppercase = bool(re.search(r'[A-Z]', password))
has_number= bool(re.search(r'[0-9]', password))
has_special = bool(re.search(r'[^a-zA-Z0-9]', password))

# print("Lowercase:", has_lowercase)
# print("Uppercase:", has_uppercase)
# print("Number:", has_number)
# print("Symbol:", has_special)

# new feature
with open("common_passwords.txt", "r") as file:
    common_passwords = {
        line.strip().lower() for line in file
    }

is_common = password.lower() in common_passwords

score = 0
if length >= 8:
    score = score + 10
if length >= 12:
    score = score + 10
if length >= 16:
    score = score + 10
if has_lowercase:
    score = score + 10
if has_uppercase:
    score = score + 10
if has_number:
    score = score + 10
if has_special:
    score = score + 10


if is_common:
    score = max(score - 20, 0) #doesnt allow score to be negative
    print("Your password is among the common passwords. Score reduced by 20.")

print("Your Score is :", score)

if score < 30:
    print("Your password is weak.")
elif score < 50:
    print("Your password is medium.")
else:
    print("Your password is strong.")



if is_common:
    print("Your password is among the common passwords , you can choose a more unique password.")
else:
    print("Your password is not among the common passwords, good job!")

