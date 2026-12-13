def zwischensumme(menge, preis_einzel):
    return menge * preis_einzel


def preis_nach_rabatt(gesamt, rabatt):
    return gesamt * (1 - rabatt / 100)


def main():
    
    artikel = input("Geben Sie den Namen des Artikels ein: ").strip().title()
    menge = int(input("Geben Sie die Menge ein: "))
    preis_einzel = float(input("Preis (€): ").replace(",", "."))
    rabatt = float(input("Geben Sie den Rabatt in % ein: ").replace(",", "."))

    gesamt = zwischensumme(menge, preis_einzel)
    endpreis = preis_nach_rabatt(gesamt, rabatt)

    print(f"-> {artikel}",
        f"{menge} x {preis_einzel:.2f} €",
        f"Rabatt {rabatt:g} %",
        f"Gesamt: {endpreis:.2f} €",
        sep=" | ",)



main()
