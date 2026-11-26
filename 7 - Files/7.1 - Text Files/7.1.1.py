file = open(r"C:\Users\Matthew\OneDrive - Erasmushogeschool Brussel\Jaar 2\Scripting with Python\7 - Tekstbestanden\ip-addresses.txt", "r")

file.seek(0)
print(file.read(41))

file.close()