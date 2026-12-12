# ZADANIE 1________________________________________________________________________________________________________________________________________________________________________
# Zdefiniuj funkcję, która oblicza średnią arytmetyczną dwóch liczb. Następnie napisz program, który pobiera z klawiatury dwie liczby całkowite i oblicza ich średnią arytmetyczną.

# def mean(x, y):
#     """Zwraca średnią arytmetyczną dwóch liczb."""
#     return (x + y) / 2


# # Pobieramy dwie liczby całkowite z klawiatury
# n1 = int(input("Podaj pierwszą liczbę całkowitą: ").strip())
# n2 = int(input("Podaj drugą liczbę całkowitą: ").strip())

# # Obliczamy średnią i wypisujemy wynik po polsku
# result = mean(n1, n2)
# print(f"Średnia arytmetyczna liczb {n1} oraz {n2} wynosi {result}.")

# ZADANIE 2________________________________________________________________________________________________________________________________________________________________________
# Zdefiniuj funkcję anonimową (lambda), która oblicza średnią arytmetyczną dwóch liczb.

# n1 = int(input("Podaj pierwszą liczbę całkowitą: ").strip())
# n2 = int(input("Podaj drugą liczbę całkowitą: ").strip())

# # Definiujemy funkcję anonimową obliczającą średnią arytmetyczną dwóch argumentów
# mean = lambda x, y: (x + y) / 2

# # Obliczamy średnią i wyświetlamy wynik po polsku
# result = mean(n1, n2)
# print(f"Średnia arytmetyczna liczb {n1} oraz {n2} wynosi {result}.")

# ZADANIE 3________________________________________________________________________________________________________________________________________________________________________
# Napisz program, który przelicza prędkość w metrach na sekundę na prędkość w kilometrach na godzinę. Zdefiniuj funkcję ms_to_kmh(ms), która zwraca obliczoną prędkość w km/h.

# def ms_to_kmh(ms):
#     return ms * 3.6

# for speed in [10, 35]:
#     print(f"{speed} m/s = {ms_to_kmh(speed):g} km/h")

# ZADANIE 4________________________________________________________________________________________________________________________________________________________________________
# Napisz program, który przelicza prędkość w metrach na sekundę na prędkość w kilometrach na godzinę. Zdefiniuj i użyj funkcji anonimowej ms_to_kmh(ms).

# ms_to_kmh = lambda ms: ms * 3.6

# speeds_ms = [10, 35]  # wartości wejściowe w m/s z przykładowego wyniku

# print("Przeliczone prędkości (m/s na km/h):")

# # Wywołujemy funkcję anonimową dla każdej prędkości i wypisujemy wynik po polsku
# for ms in speeds_ms:
#     kmh = ms_to_kmh(ms)
#     print(f"{ms} m/s = {kmh:g} km/h")

# ZADANIE 5________________________________________________________________________________________________________________________________________________________________________
# Napisz program, który oblicza średnią prędkość pojazdu. Wprowadź z klawiatury: dystans w km, liczbę godzin podróży oraz liczbę minut podróży. 
# Zdefiniuj funkcję avg_speed(distance, hours, minutes), która zwraca obliczoną średnią prędkość.

# def avg_speed(distance, hours, minutes):
#     """Zwraca średnią prędkość w km/h na podstawie dystansu oraz czasu w godzinach i minutach."""
#     total_hours = hours + minutes / 60  # zamieniamy łączny czas podróży na godziny
#     return distance / total_hours  # dzielimy dystans (km) przez czas (h)

# distance_km = float(input("Podaj dystans w km: ").strip().replace(",", "."))
# travel_hours = float(input("Podaj liczbę godzin podróży: ").strip().replace(",", "."))
# travel_minutes = float(input("Podaj liczbę minut podróży: ").strip().replace(",", "."))

# speed = avg_speed(distance_km, travel_hours, travel_minutes)
# print(f"Średnia prędkość: {speed:.1f} km/h")

# ZADANIE 6________________________________________________________________________________________________________________________________________________________________________
# Napisz program, który oblicza średnią prędkość pojazdu. Wprowadź z klawiatury: dystans w km, liczbę godzin podróży oraz liczbę minut podróży. 
# definiuj i użyj funkcji anonimowej avg_speed(distance, hours, minutes) do obliczenia wyniku.

# avg_speed = lambda distance, hours, minutes: distance / (hours + minutes / 60)

# distance_km = float(input("Podaj dystans w km: ").strip().replace(",", "."))
# travel_hours = float(input("Podaj liczbę godzin podróży: ").strip().replace(",", "."))
# travel_minutes = float(input("Podaj liczbę minut podróży: ").strip().replace(",", "."))

# speed = avg_speed(distance_km, travel_hours, travel_minutes)
# print(f"Średnia prędkość: {speed:.1f} km/h")

# ZADANIE 7________________________________________________________________________________________________________________________________________________________________________
# Zdefiniuj funkcję anonimową is_even(number), która sprawdza, czy liczba jest parzysta.

# is_even = lambda number: number % 2 == 0

# # Wczytujemy liczbę całkowitą wpisaną z klawiatury
# user_number = int(input("Podaj liczbę całkowitą: ").strip())

# # Sprawdzamy wpisaną liczbę i wypisujemy wynik po polsku
# if is_even(user_number):
#     print(f"Liczba {user_number} jest parzysta.")
# else:
#     print(f"Liczba {user_number} jest nieparzysta.")

# ZADANIE 8________________________________________________________________________________________________________________________________________________________________________
# Zdefiniuj funkcję anonimową initials(name, surname), która zwraca pierwsze litery imienia i nazwiska

# initials = lambda name, surname: name.strip()[0].upper() + surname.strip()[0].upper()

# # Pobieramy imię i nazwisko z klawiatury
# first_name = input("Podaj imię: ")
# last_name = input("Podaj nazwisko: ")

# # Wywołujemy funkcję anonimową i wyświetlamy wynik po polsku
# result = initials(first_name, last_name)
# print(f"Inicjały dla {first_name.strip()} {last_name.strip()} to: {result}")