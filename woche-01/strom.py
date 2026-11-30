def jahreskosten(verbrauch, strompreis):
        return verbrauch*strompreis*0.01


def grund(grundgebühr):
        return grundgebühr*12

def main():
        verbrauch = float(input("Verbrauch (kWh): ").replace(",","."))
        strompreis = float(input("Preis (ct/kWh): ").replace(",","."))
        grundgebühr = float(input("Grundgebühr (€/Monat): ").replace(",","."))


        annualcost = jahreskosten(verbrauch, strompreis) + grund(grundgebühr)
        print(f"Jahreskosten: {annualcost:,.2f} €")



main()
