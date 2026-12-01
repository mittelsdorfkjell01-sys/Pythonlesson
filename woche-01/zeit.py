def to_readable(seconds):
    return (f"{seconds//3600:02}:{(seconds%3600)//60:02}:{seconds%60:02}")

def to_readable2(seconds):
    return (f"{seconds//3600:02} h {(seconds%3600)//60:02} min {seconds%60:02}")




def main():
    seconds = int(input("Sekunden: "))
    print(to_readable(seconds)) 
    print(to_readable2(seconds)) 

main()
