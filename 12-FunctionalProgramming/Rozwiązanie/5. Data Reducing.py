# ZADANIE 1________________________________________________________________________________________________________________________________________________________________________
# Funkcja reduce() w Pythonie, dostępna w module functools, służy do skumulowanego stosowania funkcji do elementów obiektu iterowalnego, sprowadzając go do pojedynczej wartości.

# from functools import reduce

# reduce(function, iterable[, initializer])

# Gdzie:
# * `function`: funkcja przyjmująca dwa argumenty i wykonująca na nich operację
# # * `iterable`: obiekt iterowalny (np. lista, krotka itd.), którego elementy podlegają redukcji
# # * `initializer` (opcjonalny): wartość początkowa, od której zaczyna się proces redukcji

# Jak działa `reduce()`:
# * Przyjmuje funkcję akceptującą dwa argumenty
# # * Stosuje tę funkcję do pierwszych dwóch elementów obiektu iterowalnego
# # * Wykorzystuje wynik działania funkcji do połączenia go z kolejnym elementem
# # * Powtarza ten proces, aż wszystkie elementy zostaną przetworzone
# # * Zwraca pojedynczą, zredukowaną wartość jako wynik końcowy

# from functools import reduce

# numbers = [1, 2, 3, 4, 5]

# # Zastępujemy zwykłą funkcję add(x, y) wyrażeniem lambda x, y: x + y.
# # reduce() bierze kolejno dwa elementy i "zwija" całą listę w jedną wynikową sumę.
# result = reduce(lambda x, y: x + y, numbers)

# print(f"Suma liczb {numbers} wynosi: {result}")

# ZADANIE 2________________________________________________________________________________________________________________________________________________________________________
# Napisz program, który oblicza sumę liczb parzystych. Użyj filter(), reduce() oraz funkcji anonimowych.
# Wskazówka: najpierw użyj filtrowania, aby wyodrębnić liczby parzyste. Następnie użyj reduce(), aby obliczyć sumę tych liczb.

# from functools import reduce

# numbers = [2, 4, 6, 3, 7, 5]

# # Najpierw odsiewamy liczby nieparzyste za pomocą filter() i wyrażenia lambda sprawdzającego resztę z dzielenia przez 2.
# even_numbers = filter(lambda n: n % 2 == 0, numbers)

# # Następnie "zwijamy" wyfiltrowane liczby parzyste (2, 4, 6) do jednej sumy za pomocą reduce().
# even_sum = reduce(lambda acc, n: acc + n, even_numbers)

# print(f"Lista wejściowa: {numbers}")
# print(f"Suma liczb parzystych wynosi: {even_sum}")