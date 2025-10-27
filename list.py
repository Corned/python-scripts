items = []


def ask():
    prompt = """Haluatko
(1)Lisätä listaan
(2)Poistaa listalta vai
(3)Lopettaa?: """
    return int(input(prompt))


while True:
    op = ask()

    if op == 1:
        item = input("Mitä lisätään?: ")
        items.append(item)

    elif op == 2:
        index = int(
            input(f"Listalla on {len(items)} alkiota.\nMonesko niistä poistetaan?:")
        )
        items.pop(index)

    elif op == 3:
        print("Listalla oli tuotteet:")
        for item in items:
            print(item)
        break

	else:
		print("Virheellinen valinta.")
