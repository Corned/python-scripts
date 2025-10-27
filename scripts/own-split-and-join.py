def my_split(str, sep=" "):
    list = []

    substr_start = 0

    for start in range(len(str) - len(sep)):
        end = start + len(sep)
        char = str[start:end]

        if char == sep:
            list.append(str[substr_start : end - len(sep)])
            substr_start = end

    list.append(str[substr_start:])
    return list


def my_join(list, sep):
    str = ""
    for element in list:
        str += element + sep

    return str[0 : -len(sep)]


sentence = str(input("Kirjoita lause:"))
print(my_join(my_split(sentence, " "), ","))
print(my_join(my_split(sentence, " "), "\n"))
