def main():

    name = input("Bitte gebe Sie Ihren Namen ein: "). strip(). title()
    firstname, *middle, lastname = name.split()
    print(f"Hallo {firstname} {lastname}, willkommen! ")
    

main()


