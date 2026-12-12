# ZADANIE 1________________________________________________________________________________________________________________________________________________________________________
# Napisz program, który oblicza i wyświetla kwoty transakcji w złotych polskich (`1 EUR = 4.5 PLN`). Użyj funkcji anonimowych oraz `map()`.

# transactions_in_eur = [15.90, 38.47, 4.07, 132.70, 9.15]

# # map() stosuje funkcję anonimową do każdego elementu listy i zwraca nową kolekcję przeliczonych kwot
# transactions_in_pln = list(map(lambda x: x * 4.5, transactions_in_eur))

# print("Kwoty transakcji w PLN:")
# for amount_pln in transactions_in_pln:
#     # :.2f formatuje wynik do dwóch miejsc po przecinku, tak jak w przykładowym raporcie
#     print(f"{amount_pln:.2f}")

# ZADANIE 2________________________________________________________________________________________________________________________________________________________________________
# napisz program, który oblicza i wyświetla liczbę liter w każdym słowie. Użyj map() oraz funkcji anonimowej do obliczenia liczby liter.

# sentence = "I completely agree with you"

# # sentence.split() dzieli tekst po spacjach na listę słów: ['I', 'completely', 'agree', 'with', 'you'].
# # Funkcja map() przekazuje każde słowo do wyrażenia lambda word: len(word) i zwraca nową listę długości.
# result = list(map(lambda word: len(word), sentence.split()))

# print(f"Tekst: {sentence}")
# print(f"Liczba liter w słowach: {result}")

# ZADANIE 3________________________________________________________________________________________________________________________________________________________________________
# Napisz program, który oblicza i wyświetla łączną wartość produktów na stanie. Użyj `map()`, `sum()` oraz funkcji anonimowej. 

# stock = [(20, 5.50), (15, 8.30), (37, 3.85), (4, 11.60)]

# # Każdy element listy stock to krotka (ilość, cena_jednostkowa).
# # Funkcja anonimowa lambda item: item[0] * item[1] liczy wartość pojedynczej pozycji,
# # map() zamienia wszystkie krotki na ich wartości, a sum() sumuje je w jedną kwotę.
# total_value = sum(map(lambda item: item[0] * item[1], stock))

# print(f"Produkty na stanie: {stock}")
# print(f"Łączna wartość: {total_value:.2f}")