""" Kirjuta programm, mis küsib kasutajalt tema perekonnanime ja sugu (vali „m“ või „n“).
Programm tervitab kasutajat vastavalt soole:
Kui kasutaja valib „m“, väljasta: „Tere, härra [Perekonnanimi]!“
Kui kasutaja valib „n“, väljasta: „Tere, proua [Perekonnanimi]!“
Kui kasutaja sisestab midagi muud, väljasta: „Tere tulemast, [Perekonnanimi]! (sugu ei olegi tähtis). """

#Alusta programmi
#Küsi kasutajalt perekonnanime
#Salvesta perekonnanimi muutujasse nimi
#Küsi kasutajalt sugu (vali "m" või "n")
#Salvesta sugu muutujasse sugu
#Kui sugu on "m", siis väljasta ekraanile tervitus: "Tere, härra perekonnanimi!"
#Muul juhul, kui sugu on "n", siis väljasta ekraanile tervitus: "Tere, proua perekonnanimi!"
#Muul juhul väljasta ekraanile tervitus: "Tere tulemast, perekonnanimi! (sugu ei olegi tähtis)"
#Lõpeta programm

nimi = input("Sisesta oma perekonnanimi:")
sugu = input("Sisesta oma sugu (m/n):")

if sugu.lower() =="m":
    print(f"Tere, härra {nimi}!")
elif sugu.lower() == "n":
    print(f"Tere, proua {nimi}!")
else:
    print(f"Tere tulemast, {nimi}! (sugu ei olegi tähtis)")