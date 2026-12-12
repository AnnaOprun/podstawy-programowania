# ZADANIE 4________________________________________________________________________________________________________________________________________________________________________
# Tablica (lista) zawiera liczby od 1 do 20. Napisz program, który oblicza i wyświetla ich trzecią potęgę. Użyj map() oraz funkcji anonimowej.

# numbers = list(range(1, 21))  # liczby całkowite od 1 do 20 włącznie

# # map() przepuszcza każdą liczbę przez funkcję anonimową podnoszącą ją do potęgi trzeciej (x ** 3).
# cubes = list(map(lambda x: x ** 3, numbers))

# print(f"Liczby od 1 do 20: {numbers}")
# print(f"Trzecie potęgi tych liczb: {cubes}")

# ZADANIE 5________________________________________________________________________________________________________________________________________________________________________
# Tablica (lista) zawiera liczby od 1 do 20. Napisz program, który wyświetla tylko liczby podzielne przez 2 i 3 bez reszty. Użyj filter() oraz funkcji anonimowej.

# numbers = list(range(1, 21))  # liczby od 1 do 20

# # Liczba jest podzielna przez 2 i 3 bez reszty wtedy, gdy oba warunki: x % 2 == 0 oraz x % 3 == 0 są prawdziwe.
# # filter() zachowuje wyłącznie takie liczby z kolekcji numbers.
# divisible_by_2_and_3 = list(filter(lambda x: x % 2 == 0 and x % 3 == 0, numbers))

# print(f"Liczby od 1 do 20: {numbers}")
# print(f"Liczby podzielne przez 2 i 3 bez reszty: {divisible_by_2_and_3}")

# ZADANIE 6________________________________________________________________________________________________________________________________________________________________________
# Napisz program, który wyznacza i wyświetla listę pracowników, których nazwiska zapisane są wielkimi literami, a po nich występują imiona oddzielone przecinkiem. 

# employees = [
#     ("Smith", "Lucy"),
#     ("Jones", "Janet"),
#     ("Lee", "Jerry"),
#     ("Jackson", "Peter"),
#     ("Johnson", "Rick"),
#     ("Lewis", "Terry"),
#     ("Clarke", "Robin"),
# ]

# # Każdy element to krotka (nazwisko, imię).
# # Funkcja anonimowa zamienia nazwisko na wielkie litery (.upper()) i łączy je z imieniem przez ", ".
# formatted_employees = list(
#     map(lambda emp: f"{emp[0].upper()}, {emp[1]}", employees)
# )

# print("Lista pracowników (NAZWISKO, Imię):")
# for person in formatted_employees:
#     print(person)

# ZADANIE 7________________________________________________________________________________________________________________________________________________________________________
# W zawodach skoków narciarskich każdy zawodnik oceniany jest przez pięciu sędziów. Każdy sędzia może przyznać notę od 0 do 20 punktów. 
# Najwyższa i najniższa nota są odrzucane. Pozostałe trzy noty sumuje się, tworząc końcowy wynik uzyskany przez zawodnika.
# Oblicz i wyświetl łączne punkty uzyskane przez zawodników

# ratings = [
#     (17, 15, 16, 17, 15),
#     (16, 18, 19, 17, 19),
#     (19, 15, 15, 19, 18),
#     (18, 17, 19, 15, 16),
# ]

# # Dla każdej krotki ocen liczymy sumę wszystkich pięciu not, a następnie odejmujemy
# # najmniejszą (min(scores)) oraz największą (max(scores)) notę, zostawiając sumę trzech środkowych.
# final_scores = list(
#     map(lambda scores: sum(scores) - min(scores) - max(scores), ratings)
# )

# print("Noty końcowe zawodników:", final_scores)

# ZADANIE 8________________________________________________________________________________________________________________________________________________________________________
# Kurs edukacyjny zakończył się testem sprawdzającym wiedzę uczestników.
# Napisz program, który oblicza i wyświetla wyniki studentów, które są równe lub większe od poniższej minimalnej liczby punktów wymaganej do zaliczenia kursu:

# i. 70
# ii. 40
# iii. 30

# Użyj funkcji filter() oraz poniższej funkcji wyższego rzędu:
# def min_pts(limit):
#     return lambda pts: pts>=limit


# scores = [37, 51, 44, 23, 78, 92, 39, 84, 83, 51]
# thresholds = [70, 40, 30]

# def min_pts(limit):
#     # Zwraca funkcję anonimową sprawdzającą, czy wynik pts jest większy lub równy limit.
#     return lambda pts: pts >= limit

# # Dla każdego progu tworzymy odpowiednią funkcję sprawdzającą przez min_pts(limit)
# # i przekazujemy ją do filter(), aby wyłonić wyniki spełniające warunek zaliczenia.
# for limit in thresholds:
#     passing_scores = list(filter(min_pts(limit), scores))
#     print(f"Min {limit} pkt: {passing_scores}")

# ZADANIE 9________________________________________________________________________________________________________________________________________________________________________
# Napisz program, który wyświetla nazwy miast, w których odnotowano dodatnie temperatury. Użyj funkcji anonimowych oraz `filter()`.

# temperatures = {
#     "Krakow": 7,
#     "Warszawa": -2,
#     "Sopot": 4,
#     "Koszalin": -1,
#     "Opole": 3,
# }

# # temperatures.items() daje pary (miasto, temperatura).
# # Najpierw filtrujemy pary, w których temperatura jest dodatnia (> 0),
# # a następnie wyciągamy same nazwy miast.
# positive_cities = list(
#     map(
#         lambda item: item[0],
#         filter(lambda item: item[1] > 0, temperatures.items()),
#     )
# )

# print(f"Miasta z dodatnimi temperaturami: {' '.join(positive_cities)}")

# ZADANIE 10________________________________________________________________________________________________________________________________________________________________________
# Napisz program, który tworzy wykres słupkowy przedstawiający temperatury zarejestrowane w miastach. Dodaj tytuł wykresu oraz opisy osi X i Y.

# import matplotlib.pyplot as plt

# temperatures = {
#     "Krakow": 7,
#     "Warszawa": -2,
#     "Sopot": 4,
#     "Koszalin": -1,
#     "Opole": 3,
# }

# # Z par (miasto, temperatura) w temperatures.items() tworzymy dwie osobne listy za pomocą map() i lambda:
# # pierwsza zbiera nazwy miast (oś X), a druga odpowiadające im temperatury (oś Y).
# cities = list(map(lambda item: item[0], temperatures.items()))
# temps = list(map(lambda item: item[1], temperatures.items()))

# # Rysujemy wykres słupkowy i dodajemy tytuł oraz polskie opisy osi
# plt.bar(cities, temps)
# plt.title("Temperatury zarejestrowane w miastach")
# plt.xlabel("Miasto")
# plt.ylabel("Temperatura [°C]")

# print("Wygenerowano wykres temperatur dla miast:", ", ".join(cities))
# plt.show()

# ZADANIE 11________________________________________________________________________________________________________________________________________________________________________
# Napisz program, który wyświetla studentów, których wyniki mieszczą się w przedziale od 50 do 70 punktów. Użyj funkcji anonimowej oraz funkcji filter().

# test_results = [
#     {"name": "Peter", "result": 27},
#     {"name": "Anna", "result": 63},
#     {"name": "Robert", "result": 92},
#     {"name": "Paul", "result": 46},
#     {"name": "Barbara", "result": 52},
# ]

# # Każdy element listy to słownik z kluczami "name" oraz "result".
# # Funkcja anonimowa sprawdza, czy wynik mieści się w przedziale [50, 70] (włącznie z granicami).
# filtered_students = list(
#     filter(lambda student: 50 <= student["result"] <= 70, test_results)
# )

# print("Studenci z wynikiem od 50 do 70 punktów:")
# for student in filtered_students:
#     print(f"{student['name']} — {student['result']} pkt")

# ZADANIE 12________________________________________________________________________________________________________________________________________________________________________
# Napisz program, który wyświetla dane krajów, które zdobyły co najmniej `10` medali[cite: 18]. Użyj funkcji anonimowych oraz funkcji `filter()`.

# medals = [
#     {"country": "Denmark", "gold": 2, "silver": 4, "bronze": 6},
#     {"country": "Finland", "gold": 5, "silver": 0, "bronze": 4},
#     {"country": "USA", "gold": 12, "silver": 5, "bronze": 11},
#     {"country": "Peru", "gold": 0, "silver": 1, "bronze": 7},
# ]

# # Każdy element listy to słownik z liczbą medali złotych, srebrnych i brązowych.
# # Funkcja anonimowa sumuje wszystkie trzy kategorie medali i sprawdza, czy łączna liczba wynosi co najmniej 10.
# top_countries = list(
#     filter(
#         lambda item: item["gold"] + item["silver"] + item["bronze"] >= 10,
#         medals,
#     )
# )

# print("KRAJE Z CO NAJMNIEJ 10 MEDALAMI")
# for entry in top_countries:
#     print(f"{entry['country']}: {entry['gold']},{entry['silver']},{entry['bronze']}")

# ZADANIE 13________________________________________________________________________________________________________________________________________________________________________
# Napisz program, który tworzy wykres słupkowy przedstawiający łączną liczbę medali zdobytych przez każdy kraj. Dodaj tytuł wykresu oraz opisy osi X i Y.

# import matplotlib.pyplot as plt

# medals = [
#     {"country": "Denmark", "gold": 2, "silver": 4, "bronze": 6},
#     {"country": "Finland", "gold": 5, "silver": 0, "bronze": 4},
#     {"country": "USA", "gold": 12, "silver": 5, "bronze": 11},
#     {"country": "Peru", "gold": 0, "silver": 1, "bronze": 7},
# ]

# # Z listy słowników budujemy za pomocą map() i lambda dwie listy:
# # countries dla osi poziomej X oraz total_medals (suma złotych, srebrnych i brązowych) dla osi pionowej Y.
# countries = list(map(lambda entry: entry["country"], medals))
# total_medals = list(
#     map(
#         lambda entry: entry["gold"] + entry["silver"] + entry["bronze"],
#         medals,
#     )
# )

# # Tworzymy wykres słupkowy z tytułem oraz opisami obu osi w języku polskim
# plt.bar(countries, total_medals)
# plt.title("Łączna liczba medali zdobytych przez poszczególne kraje")
# plt.xlabel("Kraj")
# plt.ylabel("Liczba medali")

# print("Wygenerowano wykres liczby medali dla krajów:", ", ".join(countries))
# plt.show()

# ZADANIE 14________________________________________________________________________________________________________________________________________________________________________
# Napisz program, który oblicza procent nieprawidłowo napełnionych butelek. Użyj funkcji filter() wraz z funkcją wyższego rzędu.

# capacity = 500
# tolerance_pct = 2
# filled_bottles = [508, 500, 512, 499, 492, 511, 503, 476, 501, 509]


# def out_of_tolerance(nominal_capacity, tol_percent):
#     """Zwraca funkcję sprawdzającą, czy objętość volume wykracza poza dopuszczalną tolerancję."""
#     delta = nominal_capacity * tol_percent / 100
#     lower_bound = nominal_capacity - delta
#     upper_bound = nominal_capacity + delta
#     return lambda volume: volume < lower_bound or volume > upper_bound


# # Funkcja wyższego rzędu tworzy predykat dla 500 ml i tolerancji 2% (czyli poza przedziałem [490, 510]).
# # filter() wyłania wyłącznie butelki napełnione nieprawidłowo.
# incorrect_bottles = list(
#     filter(out_of_tolerance(capacity, tolerance_pct), filled_bottles)
# )

# incorrect_pct = (len(incorrect_bottles) / len(filled_bottles)) * 100

# print(f"Pojemność butelki:       {capacity}ml")
# print(f"Tolerancja napełniania:  {tolerance_pct}%")
# print(f"Napełnione butelki:      {','.join(str(b) for b in filled_bottles)}")
# print(f"Nieprawidłowo napełnione: {incorrect_pct:.0f}%")
