import re

file = open(r"C:\Users\Matthew\OneDrive - Erasmushogeschool Brussel\Jaar 2\Scripting with Python\7 - Tekstbestanden\ip-addresses.txt", "r")

lines = file.readlines()

for line in lines:
    line = line.strip()

    print(line)

    if line == "230.233.251.186" or line == "29.66.32.160":
        print("OPGEPAST, dit ip adres behoort tot een hacker!!")

file.close()