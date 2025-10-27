import time

try:
    file = open("muistio.txt", "r")
    file.close()
except FileNotFoundError:
    print("Oletusmuistioa ei löydy, luodaan tiedosto.")
    file = open("muistio.txt", "w")
    file.close()


current_file = "muistio.txt"
instructions = """(1) Lue muistikirjaa
(2) Lisää merkintä
(3) Tyhjennä muistikirja
(4) Vaihda muistiota
(5) Lopeta"""

while True:
    print("Käytetään muistiota: " + current_file)
    print(instructions)
    op = int(input("Mitä haluat tehdä?: "))

    if op == 1:
        file = open(current_file, "r")
        lines = file.readlines()
        file.close()
        for line in lines:
            print(line.strip())

    elif op == 2:
        new_line = input("Kirjoita uusi merkintä: ")
        new_line_with_date = f"{new_line}:::{time.strftime('%X %x')}"
        file = open(current_file, "a")
        _ = file.write(new_line_with_date)
        file.close()

    elif op == 3:
        file = open(current_file, "w")
        file.close()
        print("Muistio tyhjennetty.")

    elif op == 4:
        new_file_name = input("Anna tiedoston nimi: ")
        try:
            file = open(new_file_name, "r")
            file.close()
        except FileNotFoundError:
            print("Tiedostoa ei löydy, luodaan tiedosto.")
            file = open(new_file_name, "w")
            file.close()

        current_file = new_file_name

    elif op == 5:
        print("Lopetetaan.")
        break

    else:
        print("Tuntematon valinta")
