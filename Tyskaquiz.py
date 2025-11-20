Rätt = 0
Fel = 0

väljsida = input("3A, 3B eller 3C\n")

if väljsida == "3A" or "3a":
    Ett = input("Vad är leta efter på tyska?\n")
    if Ett == "Suchen" or "suchen" or "SUCHEN":
        print("Korrekt")
        Rätt += 1
    else:
        print("Fel! Det är Suchen")
        Fel += 1
    
    Två = input("Vad är borta på tyska?\n")
    if Två == "Weg" or "weg" or "WEG":
        print("Korrekt!")
        Rätt += 1
    else:
        print("Fel! Det är weg.")
        Fel += 1
    
    Tre = input("Vad är Grannen på tyska?\n")
    if Tre == "Der Nachbar" or "Der nachbar" or "der nachbar" or "der Nachbar":
        print("Korrekt!")
        Rätt += 1
    else:
        print("FEL! Det är Der Nachbar")
        Fel += 1
    
    Fyra = input("Vad är Skogen på tyska?\n")
    if Fyra == "Der Wald" or "Der wald" or "der wald":
        print("Korrekt!")
        Rätt += 1
    else:
        print("Fel! Det är Der Wald!")
        Fel += 1
    
    

print(Rätt + "rätt")
print("och" + Fel + "fel!")