# ZADANIE 1________________________________________________________________________________________________________________________________________________________________________
# Kurs edukacyjny kończy się testem sprawdzającym wiedzę uczestników. Aby zaliczyć kurs, uczestnik musi uzyskać minimalną liczbę punktów. 
# Poniższy program zawiera funkcję wyższego rzędu min_pts, która zwraca inną funkcję.

# def min_pts(limit):
#     """Zwraca funkcję sprawdzającą, czy liczba punktów osiąga wymagany próg limit."""
#     def check(pts):
#         if pts >= limit:
#             return True
#         return False
#     return check  # zwracamy samą funkcję check (bez nawiasów), a nie jej wynik


# print("=== MINIMALNIE 50 PUNKTÓW DO ZALICZENIA ===")
# assess_test = min_pts(50)  # otrzymujemy funkcję sprawdzającą próg 50 punktów
# print(f"52 pkt -> {assess_test(52)}")
# print(f"39 pkt -> {assess_test(39)}")

# print("=== MINIMALNIE 60 PUNKTÓW DO ZALICZENIA ===")
# assess_test = min_pts(60)  # otrzymujemy nową funkcję sprawdzającą próg 60 punktów
# print(f"52 pkt -> {assess_test(52)}")
# print(f"39 pkt -> {assess_test(39)}")


# ZADANIE 2________________________________________________________________________________________________________________________________________________________________________
# W Pythonie funkcja sorted() służy do zwracania nowej posortowanej listy na podstawie elementów dowolnego obiektu iterowalnego, takiego jak lista, krotka lub słownik. 
# Nie modyfikuje oryginalnego obiektu iterowalnego, lecz zwraca nową posortowaną listę.
# Jednym z opcjonalnych argumentów funkcji sorted() może być funkcja pełniąca rolę klucza (key) przy porównywaniu elementów podczas sortowania.
# Na przykład można przekazać funkcję, która wyciąga z elementów określoną wartość.
# Znajdź w internecie składnię funkcji sorted(). Następnie użyj tej funkcji, aby posortować listę imion według ich długości (liczby liter). 
# Zdefiniuj funkcję anonimową, której użyjesz jako argumentu funkcji sorted().

# names = [
#     "James",
#     "Emily",
#     "William",
#     "Olivia",
#     "Benjamin",
#     "Sophia",
#     "Henry",
# ]

# # Funkcja sorted() przyjmuje opcjonalny parametr key określający, po jakiej wartości porównujemy elementy.
# # Przekazujemy wyrażenie lambda name: len(name), więc każde imię będzie oceniane po liczbie swoich liter.
# sorted_names = sorted(names, key=lambda name: len(name))

# print("Posortowana lista imion według długości:")
# for name in sorted_names:
#     print(name)