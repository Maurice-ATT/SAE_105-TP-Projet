import csv
from matplotlib import pyplot as plt

donne_2008 = []
donne_2016 = []
donne_2021 = []
donne_2023 = []
metadonne_communes = []

with open('donnees_2008.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        donne_2008.append(row)

with open('donnees_2016.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        donne_2016.append(row)

with open('donnees_2021.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        donne_2021.append(row)

with open('donnees_2023.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        donne_2023.append(row)

with open('metadonnees_communes.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        metadonne_communes.append(row)

#print(donne_2008)


bourgogne_2008 = []
bourgogne_2016 = []
bourgogne_2021 = []
bourgogne_2023 = []

Aux=[]
Nev=[]

for i in donne_2008:
    if i[6]=='Auxerre' :
        bourgogne_2008.append(i)
    elif i[6]=='Nevers' :
        bourgogne_2008.append(i)
Aux.append(bourgogne_2008[1][9])
Nev.append(bourgogne_2008[0][9])

for i in donne_2016:
    if i[6]=='Auxerre' :
        bourgogne_2016.append(i)
    elif i[6]=='Nevers' :
        bourgogne_2016.append(i)
Aux.append(bourgogne_2016[1][9])
Nev.append(bourgogne_2016[0][9])

for i in donne_2021:
    if i[2] == '89024' or i[2] == '58194':
        bourgogne_2021.append(i)
Aux.append(bourgogne_2021[1][5])
Nev.append(bourgogne_2021[0][5])

for i in donne_2023:
    if i[7 ]=='Auxerre' :
        bourgogne_2023.append(i)
    elif i[7]=='Nevers' :
        bourgogne_2023.append(i)
Aux.append(bourgogne_2023[1][10])
Nev.append(bourgogne_2023[0][10])

print(Aux,Nev)
for i in range (len(Aux)):
    Aux[i]=int(Aux[i])

for i in range(len(Nev)):
    Nev[i] = int(Nev[i])

dates = [2008, 2016, 2021, 2023]

plt.plot(dates, Aux, color='b', label='Auxerre')
plt.plot(dates, Nev, color='r', label='Nevers')

plt.scatter(dates, Aux, color='b')
plt.scatter(dates, Nev, color='r')

plt.title("Population à Auxerre et Nevers")
plt.ylabel("Population")
plt.xlabel("Années")
plt.legend()
plt.show()