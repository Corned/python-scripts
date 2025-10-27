import pickle
import time

filename = "muistio.dat"
instructions_prompt = """(1) Lue muistikirjaa
(2) Lisää merkintä
(3) Muokkaa merkintää
(4) Poista merkintä
(5) Tallenna ja lopeta

Mitä haluat tehdä?: """


def get_timestamp():
    return time.strftime("%X %x")


def load_notes():
    file = open(filename, "rb")
    data = pickle.load(file)
    file.close()
    return data


def save_data(data):
    file = open(filename, "wb")
    pickle.dump(data, file)
    file.close()
    return data


def main():
    data = []

    try:
        data = load_notes()
    except FileNotFoundError:
        print("Virhe tiedostossa, luodaan uusi muistio.dat.")
        data = save_data([])

    while True:
        op: int = -1
        try:
            op = int(input(instructions_prompt))
        except ValueError:
            print("Tuntematon valinta")
            continue

        if op == 1:
            for note in data:
                print(note)

        elif op == 2:
            note = input("Kirjoita uusi merkintä: ")
            timestamp = time.strftime("%X %x")
            data.append(f"{note}:::{timestamp}")

        elif op == 3:
            index = int(
                input(f"Listalla on {len(data)} merkintää. Mitä niistä muutetaan?: ")
            )

            index -= 1
            if 0 <= index < len(data):
                print(data[index])
                new_note = input("Anna uusi teksti: ")
                timestamp = time.strftime("%X %x")
                data[index] = f"{new_note}:::{timestamp}"
            else:
                print("Virheellinen indeksi.")

        elif op == 4:
            index = int(
                input(f"Listalla on {len(data)} merkintää. Mitä niistä poistetaan?: ")
            )

            index -= 1
            if 0 <= index < len(data):
                removed_note = data.pop(index)
                print("Poistettiin merkintä " + removed_note)
            else:
                print("Virheellinen indeksi.")

        elif op == 5:
            save_data(data)
            print("Lopetetaan.")
            break


if __name__ == "__main__":
    main()
