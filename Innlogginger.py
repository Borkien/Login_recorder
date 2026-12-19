GRENSE = 3

import csv

OK = 0 # variabel for vellykkede innlogginger
FEILET = 0 # variabel for mislykkede innlogginger

with open("innlogginger.csv", "r") as f:
    data = csv.reader(f)
    for row in data:
        if row[4] == "OK": # trekker info fra rad 4
            OK = OK + 1 #
        elif row[4] == "FEILET": # trekker info fra rad 4
            FEILET = FEILET + 1

total = OK + FEILET

print("Totalt antall forsøk:", total)
print("Vellykkede (OK):", OK)
print("Mislykkede (FEILET):", FEILET)