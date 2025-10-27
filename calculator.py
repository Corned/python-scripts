import math


def int_input():
    while True:
        try:
            value = int(input("Anna luku: "))
            return value
        except ValueError:
            print("Virheellinen syöte!")


a = int_input()
b = int_input()


while True:
    print("(1) +")
    print("(2) -")
    print("(3) *")
    print("(4) /")
    print("(5)sin(luku1/luku2)")
    print("(6)cos(luku1/luku2)")
    print("(7)Vaihda luvut")
    print("(8)Lopeta")
    print("Valitut luvut: ", a, b)

    op = int(input("Tee valinta (1-8): "))
    result = 0

    if op == 1:
        result = a + b
    elif op == 2:
        result = a - b
    elif op == 3:
        result = a * b
    elif op == 4:
        result = a / b
    elif op == 5:
        result = math.sin(a / b)
    elif op == 6:
        result = math.cos(a / b)
    elif op == 7:
        a = int_input()
        b = int_input()
        continue
    elif op == 8:
        break
    else:
        print("Valintaa ei tunnistettu.")

    print("Tulos on:", result)
