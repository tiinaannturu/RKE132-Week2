""" 
Arstid soovitavad juua päevas 2 liitrit vett.
Kirjuta programm, mis küsib kasutajalt, kui palju klaase vett ta juba joonud on. Oletame, et üks klaas = 250 ml.
Programm arvutab, mitu protsenti päevanormist on täidetud, ja annab tagasisidet:
Kui protsent < 50: väljasta: „Joo rohkem vett, keha vajab seda!“
Kui protsent < 100: väljasta: „Tubli, jätka samas vaimus!“
Kui protsent ≥ 100: väljasta: „Suurepärane, oled oma päevase eesmärgi täitnud!“
 """
#Alusta programmi
#Küsi kasutajalt, mitu klaasi vett on joodud.
#Salvesta klaaside arv muutujasse klaasid
#Arvuta joodud vee kogus liitrites: kogus = klaasid * 0,25
#Arvuta protsent päevanormist: protsent = (kogus/2) * 100
#Kui protsent <= 50: väljasta ekraanile: „Joo rohkem vett, keha vajab seda!“
#Muidu, kui protsent < 100: väljasta ekraanile: „Tubli, jätka samas vaimus!“
#Kui protsent ≥ 100: väljasta ekraanile: „Suurepärane, oled oma päevase eesmärgi täitnud!“
#Lõpeta programm

päevane_norm = 2000
klaasi_maht = 250
klaasid = int(input("Mitu klaasi vett oled täna joonud?"))

joodud_ml = klaasid * klaasi_maht
percent = (joodud_ml / päevane_norm) * 100

if percent <= 50:
    print("Joo rohkem vett, keha vajab seda!")
elif percent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")