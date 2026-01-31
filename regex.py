import re

passwords = ["Franci!3", "armando2", "rei", "JOHAN", "prove123!BBBBBBBBBB"]

i = 0
while i < len(passwords):
    password = passwords[i]

    shkronjat = re.findall(r"[A-Za-z]", password)
    numrat = re.findall(r"\d", password)
    karakteret = re.findall(r"[^A-Za-z0-9]", password)  # ^ - NOT 

    if len(password) < 12:
        print("Password too short.")
    if not shkronjat:
        print("Password duhet te kete te pakten nje shkronje")
    if not numrat:
        print("Password duhet te kete te pakten nje numer")
    if not karakteret:
        print("Password duhet te kete te pakten nje special character")

    i += 1
