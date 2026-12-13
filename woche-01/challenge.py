def flaeche(breite, hoehe):
    return breite * hoehe


def farbe_eimer(flaeche):
    return int(flaeche // 10 + (flaeche % 10 > 0))


def main():
    breite = float(input("Breite in m: ").replace(",", "."))
    hoehe = float(input("Höhe in m: ").replace(",", "."))
    wandflaeche = flaeche(breite, hoehe)

    print(f"Die Wand hat {wandflaeche:.2f} m²")
    print(f"Du brauchst {farbe_eimer(wandflaeche)} Eimer Farbe")


main()
