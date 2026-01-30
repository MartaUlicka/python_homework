def silnia(n):
    wynik = 1

    for i in range(1, n + 1):
        wynik = wynik * i

    return wynik


liczba = int(input("Enter a number: "))
print("Factorial is: ", silnia(liczba))

