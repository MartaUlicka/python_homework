lista = [1, [2, 3], [4, [5, 6]], 7]

def flatten(lista):
    wynik = []

    for element in lista:
        if isinstance(element, list):
            wynik.extend(flatten(element))
        else:
            wynik.append(element)

    return wynik

lista = [1, [2, 3], [4, [5, 6]], 7]
print(flatten(lista))

