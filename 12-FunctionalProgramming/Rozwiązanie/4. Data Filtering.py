# ZADANIE 1________________________________________________________________________________________________________________________________________________________________________
# Zapisz listę pracowników w tablicy (liście) napisów. Następnie napisz program, który wyświetla osoby, których nazwiska zaczynają się na literę `'J'`. 
# Użyj funkcji anonimowych oraz `filter()`. Przykładowy wynik[cite: 12]:

# employees = [
#     "SMITH Lucy",
#     "JONES Janet",
#     "LEE Jerry",
#     "JACKSON Peter",
#     "JOHNSON Rick",
#     "LEWIS Terry",
#     "CLARKE Robin",
# ]

# # Na liście nazwisko stoi na początku każdego wpisu (przed spacją), więc sprawdzamy pierwszy znak e[0] == "J".
# # filter() zachowuje tylko te elementy, dla których funkcja lambda zwraca True.
# emp_J = list(filter(lambda e: e[0] == "J", employees))

# print("Pracownicy z nazwiskiem na literę J:")
# for employee in emp_J:
#     print(employee)

# ZADANIE 2________________________________________________________________________________________________________________________________________________________________________
# Fotoradar umieszczony w mieście mierzy prędkość przejeżdżających pojazdów. Maksymalna dozwolona prędkość pojazdów wynosi 50 km/h.
# Napisz program, który wyświetla wartości prędkości wyższe niż dozwolona prędkość. Użyj funkcji anonimowych oraz filter().

# recorded_speeds = [48, 47, 54, 50, 42, 68, 39, 46]
# speed_limit = 50

# # Funkcja filter() zostawia tylko te pomiary, dla których wyrażenie lambda zwraca True.
# # Używamy ostrego znaku większości (>), ponieważ dozwolone 50 km/h nie jest przekroczeniem.
# too_high_speeds = list(filter(lambda speed: speed > speed_limit, recorded_speeds))

# print(f"Zarejestrowane wartości: {','.join(str(s) for s in recorded_speeds)}")
# print(f"Zbyt wysoka prędkość: {','.join(str(s) for s in too_high_speeds)}")

# ZADANIE 3________________________________________________________________________________________________________________________________________________________________________
# Oceny końcowe uzyskane przez studentów na przedmiocie „Geografia ekonomiczna” znajdują się w tablicy (liście). 
# Napisz program, który oblicza średnią arytmetyczną ocen, z pominięciem ocen niedostatecznych (`2.0`). Użyj funkcji `filter()` wraz z funkcją anonimową.

# grades = [3.0, 5.0, 2.0, 3.5, 4.0, 4.0, 3.5, 2.0, 4.0, 2.0]

# # filter() przepuszcza każdą ocenę przez wyrażenie lambda grade: grade != 2.0
# # i zachowuje tylko te, które nie są równe 2.0 (w Pythonie 2 == 2.0, więc warunek != 2.0 wykluczy oba zapisy).
# valid_grades = list(filter(lambda grade: grade != 2.0, grades))

# # Średnia arytmetyczna to suma przefiltrowanych ocen podzielona przez ich liczbę
# mean_grade = sum(valid_grades) / len(valid_grades)

# print(f"Średnia arytmetyczna dla ocen różnych od 2.0 wynosi {mean_grade:.2f}")