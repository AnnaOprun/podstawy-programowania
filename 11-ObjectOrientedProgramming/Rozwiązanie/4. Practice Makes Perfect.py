# ZADANIE 1________________________________________________________________________________________________________________________________________________________________________
#   ...
# ZADANIE 2________________________________________________________________________________________________________________________________________________________________________
#   ...
# ZADANIE 3________________________________________________________________________________________________________________________________________________________________________
#   ...
# ZADANIE 4________________________________________________________________________________________________________________________________________________________________________
# E-book to książka cyfrowa, którą można czytać za pomocą komputera lub innych urządzeń elektronicznych (czytników e-booków).
# Napisz program, w którym zdefiniujesz klasę opisującą stany i zachowania e-booka. Każda książka ma tytuł, autora, liczbę stron oraz numer bieżącej strony, 
# która jest aktualnie czytana. Książkę można otworzyć — wtedy możemy ją czytać. Jeśli książka jest otwarta, można przejść do następnej lub poprzedniej strony.
# Umieść klasę opisującą e-booki w osobnym pliku/module. W głównym pliku programu spróbuj użyć e-booka.

# class EBook:
#     # Konstruktor: ustawia tytuł, autora, liczbę stron oraz początkowy stan (zamknięty, strona 1)
#     def __init__(self, title, author, total_pages):
#         self.title = title              # tytuł książki
#         self.author = author            # autor książki
#         self.total_pages = total_pages  # łączna liczba stron
#         self.current_page = 1           # aktualnie czytana strona (zaczynamy od 1)
#         self.is_open = False            # czy książka jest otwarta (na start zamknięta)

#     # Otwiera książkę
#     def open_book(self):
#         self.is_open = True
#         print("Otwarto e-booka.")

#     # Zamyka książkę
#     def close_book(self):
#         self.is_open = False
#         print("Zamknięto e-booka.")

#     # Przechodzi o określoną liczbę stron do przodu (tylko gdy książka jest otwarta)
#     def next_page(self, pages=1):
#         if not self.is_open:
#             print("Nie można zmienić strony — książka jest zamknięta.")
#             return
#         # Pilnujemy, aby nie przekroczyć ostatniej strony
#         self.current_page = min(self.total_pages, self.current_page + pages)

#     # Przechodzi o określoną liczbę stron do tyłu (tylko gdy książka jest otwarta)
#     def previous_page(self, pages=1):
#         if not self.is_open:
#             print("Nie można zmienić strony — książka jest zamknięta.")
#             return
#         # Pilnujemy, aby numer strony nie spadł poniżej 1
#         self.current_page = max(1, self.current_page - pages)

#     # Wyświetla aktualny status książki
#     def show_status(self):
#         status_strony = "otwarta" if self.is_open else "zamknięta"
#         print("=== STATUS E-BOOKA ===")
#         print(f"Tytuł: {self.title}")
#         print(f"Autor: {self.author}")
#         print(f"Liczba stron: {self.total_pages}")
#         print(f"Aktualna strona: {self.current_page}")
#         print(f"Stan: {status_strony}")


# def main():
#     # i. Utworzenie obiektu e-booka z wartościami początkowymi przekazanymi do __init__
#     book = EBook("Clean Code", "Robert C. Martin", 464)

#     # ii. Otwarcie książki
#     book.open_book()

#     # iii. Wyświetlenie statusu książki
#     book.show_status()

#     # iv. Przeczytanie kilku stron (np. przejście o 12 stron do przodu)
#     book.next_page(12)

#     # v. Ponowne wyświetlenie statusu książki
#     book.show_status()

#     # vi. Zamknięcie książki
#     book.close_book()

#     # vii. Próba czytania/zmiany stron przy zamkniętej książce
#     book.next_page(5)

# if __name__ == "__main__":
#     main()

# ZADANIE 5________________________________________________________________________________________________________________________________________________________________________
# Termometr medyczny mierzy temperaturę pacjenta w zakresie od 34.0 do 42.0 stopni Celsjusza, z dokładnością do 0.1 stopnia. 
# Napisz program, w którym zdefiniujesz klasę opisującą stany i zachowania termometru. Termometr powinien umożliwiać pomiar temperatury (zrób to, generując losową liczbę 
# z zakresu od 34.0 do 42.0) oraz wyświetlanie zmierzonej wartości. 
# Jeśli temperatura wynosi co najmniej 37 stopni Celsjusza, termometr powinien dodatkowo wyświetlić komunikat 'Fever' (gorączka), np.:  Temperature: 37.2C (fever)
# Gdy temperatura wynosi co najmniej 41.0, termometr powinien dodatkowo wypisać komunikat 'CRITICAL TEMPERATURE!!'. 
# Umieść definicję klasy i główny program w osobnych plikach. Następnie użyj programu i wykonaj krok

# import random

# # Klasa opisująca stany i zachowania termometru medycznego
# class Thermometer:
#     # Konstruktor: ustawia stan wyłączony oraz brak jeszcze zmierzonej temperatury
#     def __init__(self):
#         self.is_on = False              # czy termometr jest włączony (domyślnie False)
#         self.temperature = None         # ostatnio zmierzona temperatura (na start None)

#     # Włącza termometr
#     def turn_on(self):
#         self.is_on = True
#         print("Termometr włączony.")

#     # Wyłącza termometr
#     def turn_off(self):
#         self.is_on = False
#         print("Termometr wyłączony.")

#     # Mierzy temperaturę w zakresie 34.0 - 42.0 z dokładnością do 0.1 stopnia
#     def measure_temperature(self):
#         if not self.is_on:
#             print("Nie można zmierzyć temperatury — termometr jest wyłączony.")
#             return
#         # uniform(34.0, 42.0) losuje liczbę zmiennoprzecinkową z zakresu, a round(..., 1) daje dokładność 0.1
#         self.temperature = round(random.uniform(34.0, 42.0), 1)
#         print(f"Zmierzono temperaturę: {self.temperature}°C")

#     # Wyświetla zmierzoną temperaturę oraz komunikaty ostrzegawcze dla wysokich wartości
#     def display_temperature(self):
#         if not self.is_on:
#             print("Termometr jest wyłączony.")
#             return
#         if self.temperature is None:
#             print("Brak pomiaru — najpierw zmierz temperaturę.")
#             return

#         # Podstawowy komunikat z temperaturą
#         message = f"Temperature: {self.temperature}C"

#         # Od 37.0°C wzwyż dodajemy informację o gorączce
#         if self.temperature >= 37.0:
#             message += " (fever)"

#         print(message)

#         # Od 41.0°C wzwyż dodatkowo wypisujemy komunikat o temperaturze krytycznej
#         if self.temperature >= 41.0:
#             print("CRITICAL TEMPERATURE!!")


# def main():
#     # i. Utworzenie termometru
#     thermometer = Thermometer()

#     # ii. Włączenie termometru
#     thermometer.turn_on()

#     # iii. Pomiar temperatury
#     thermometer.measure_temperature()

#     # iv. Wyświetlenie temperatury
#     thermometer.display_temperature()

#     # v. Wyłączenie termometru
#     thermometer.turn_off()

# if __name__ == "__main__":
#     main()

# ZADANIE 6________________________________________________________________________________________________________________________________________________________________________
# Konto bankowe ma 26-cyfrowy numer przypisywany podczas tworzenia konta. Początkowe saldo konta wynosi PLN 0. Na konto można wpłacać dowolną kwotę. 
# Można też wypłacać z konta dowolną kwotę, pod warunkiem że nie przekracza ona salda konta. Jeśli spróbujesz wypłacić większą kwotę, wyświetlony zostanie następujący 
# komunikat:"Insufficient funds on the account". W dowolnym momencie możliwe jest wyświetlenie informacji o numerze oraz saldzie konta bankowego.

# class BankAccount:
#     # Konstruktor: ustawia 26-cyfrowy numer konta oraz początkowe saldo 0.0
#     def __init__(self, account_number):
#         self.account_number = account_number  # numer konta bankowego
#         self.balance = 0.0                    # początkowe saldo wynosi PLN 0

#     # Wpłaca podaną kwotę na konto
#     def deposit(self, amount):
#         if amount > 0:
#             self.balance += amount
#             print(f"Wpłacono PLN {amount:.2f}".replace(".", ","))
#         else:
#             print("Kwota wpłaty musi być dodatnia.")

#     # Wypłaca podaną kwotę, jeśli saldo na to pozwala
#     def withdraw(self, amount):
#         if amount <= 0:
#             print("Kwota wypłaty musi być dodatnia.")
#             return
#         if amount > self.balance:
#             print("Insufficient funds on the account")
#         else:
#             self.balance -= amount
#             print(f"Wypłacono PLN {amount:.2f}".replace(".", ","))

#     # Wyświetla numer konta oraz aktualne saldo w wymaganym formacie
#     def display_info(self):
#         formatted_balance = f"{self.balance:.2f}".replace(".", ",")
#         print(f"Bank Account No: {self.account_number}")
#         print(f"Balance: PLN {formatted_balance}")


# def main():
#     # i. Utworzenie konta bankowego o podanym numerze
#     account = BankAccount("12 3456 5555 9090 1111 0000 7722")

#     # ii. Wyświetlenie salda konta
#     account.display_info()

#     # iii. Wpłata PLN 25,30
#     account.deposit(25.30)

#     # iv. Wyświetlenie salda konta
#     account.display_info()

#     # v. Próba wypłaty PLN 31,70 (więcej niż saldo 25,30 -> komunikat o braku środków)
#     account.withdraw(31.70)

#     # vi. Wyświetlenie salda konta
#     account.display_info()

#     # vii. Wypłata PLN 14
#     account.withdraw(14)

#     # viii. Wyświetlenie salda konta (powinno zostać 11,30)
#     account.display_info()

# if __name__ == "__main__":
#     main()

# ZADANIE 7________________________________________________________________________________________________________________________________________________________________________
# Napisz program zawierający klasę Statistics, która opisuje właściwości dowolnego zbioru liczb.

# class Statistics:
#     # Konstruktor: tworzy pustą listę na liczby oraz atrybuty na obliczone statystyki
#     def __init__(self):
#         self.numbers = []       # lista przechowująca liczby
#         self.minimum = None     # najmniejsza liczba
#         self.maximum = None     # największa liczba
#         self.mean = None        # średnia arytmetyczna
#         self.median = None      # mediana

#     # i. Dodaje liczbę podaną jako argument (np. wczytaną z klawiatury) do listy
#     def add_number(self, number):
#         self.numbers.append(number)

#     # Wczytuje liczbę z klawiatury i dodaje ją do zbioru
#     def add_number_from_keyboard(self):
#         value = float(input("Podaj liczbę: "))
#         # Jeśli liczba jest całkowita (np. 12.0), zamieniamy na int dla czystszego zapisu
#         if value.is_integer():
#             value = int(value)
#         self.add_number(value)

#     # ii. Wyświetla wszystkie liczby oddzielone spacją
#     def display_numbers(self):
#         print("Liczby:", " ".join(str(n) for n in self.numbers))

#     # iii. Wyznacza największą liczbę
#     def calculate_maximum(self):
#         if not self.numbers:
#             self.maximum = None
#             return None
#         self.maximum = max(self.numbers)
#         return self.maximum

#     # iv. Wyznacza najmniejszą liczbę
#     def calculate_minimum(self):
#         if not self.numbers:
#             self.minimum = None
#             return None
#         self.minimum = min(self.numbers)
#         return self.minimum

#     # v. Oblicza średnią arytmetyczną liczb
#     def calculate_mean(self):
#         if not self.numbers:
#             self.mean = None
#             return None
#         self.mean = sum(self.numbers) / len(self.numbers)
#         return self.mean

#     # vi. Oblicza medianę (środkową wartość po posortowaniu; dla parzystej liczby elementów średnia z dwóch środkowych)
#     def calculate_median(self):
#         if not self.numbers:
#             self.median = None
#             return None
#         sorted_nums = sorted(self.numbers)
#         count = len(sorted_nums)
#         mid = count // 2
#         if count % 2 == 1:
#             self.median = sorted_nums[mid]
#         else:
#             self.median = (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
#         return self.median

#     # Pomocnicza metoda przeliczająca wszystkie statystyki naraz
#     def calculate_all(self):
#         self.calculate_minimum()
#         self.calculate_maximum()
#         self.calculate_mean()
#         self.calculate_median()

#     # vii. Wypisuje obliczone / wyznaczone wielkości statystyczne
#     def print_statistics(self):
#         print("=== STATYSTYKI ===")
#         print(f"Minimum:             {self.minimum}")
#         print(f"Maksimum:            {self.maximum}")
#         print(f"Średnia arytmetyczna: {self.mean}")
#         print(f"Mediana:             {self.median}")


# def main():
#     stats = Statistics()

#     # Dodanie liczb z treści zadania: 12, 37, 6, 9, 17
#     for num in [12, 37, 6, 9, 17]:
#         stats.add_number(num)

#     # wczytanie liczby z klawiatury
#     # ile = int(input("Ile liczb chcesz podać? "))
#     # for _ in range(ile):
#     #     stats.add_number_from_keyboard()

#     # Wyświetlenie wszystkich liczb oddzielonych spacją
#     stats.display_numbers()

#     # Obliczenie i wypisanie statystyk
#     stats.calculate_all()
#     stats.print_statistics()

# if __name__ == "__main__":
#     main()

# ZADANIE 8________________________________________________________________________________________________________________________________________________________________________
# Klasa Contact zawiera pola name, email oraz telephone umożliwiające opisanie pojedynczego kontaktu w smartfonie. 
# Klasa Contact_List pozwala przechowywać kontakty (przechowuj obiekty opisujące kontakty w tablicy / liście) i wykonywać następujące operacje:
    # i. Dodanie nowego kontaktu
    # ii. Wyświetlenie listy kontaktów
# Napisz program składający się z 3 plików (smartphone.py, contact.py, contact_list.py). 
# W głównym programie (smartphone.py) utwórz obiekt reprezentujący listę kontaktów i dodaj dane następujących osób

# class Contact:
#     # Konstruktor: ustawia imię/nazwę, adres e-mail oraz numer telefonu
#     def __init__(self, name, email, telephone):
#         self.name = name            # imię i nazwisko / nazwa kontaktu
#         self.email = email          # adres e-mail
#         self.telephone = telephone  # numer telefonu

#     # Czytelna reprezentacja tekstowa pojedynczego kontaktu
#     def __str__(self):
#         return f"{self.name:<15} {self.email:<22} {self.telephone}"


# # Klasa przechowująca listę obiektów Contact i zarządzająca nimi
# class Contact_List:
#     # Konstruktor: tworzy pustą listę kontaktów
#     def __init__(self):
#         self.contacts = []  # lista przechowująca obiekty klasy Contact

#     # i. Dodaje nowy obiekt kontaktu do listy
#     def add_contact(self, contact):
#         self.contacts.append(contact)

#     # ii. Wyświetla wszystkie kontakty z listy
#     def display_contacts(self):
#         print("=== LISTA KONTAKTÓW ===")
#         if not self.contacts:
#             print("Brak kontaktów na liście.")
#             return
#         for index, contact in enumerate(self.contacts, start=1):
#             print(f"{index}. {contact}")


# # Program główny (odpowiednik smartphone.py)
# def main():
#     # Tworzenie obiektu reprezentującego listę kontaktów
#     phone_contacts = Contact_List()

#     # Dodawanie kontaktów z treści zadania
#     phone_contacts.add_contact(Contact("John Brown", "brown@onet.pl", "555234000"))
#     phone_contacts.add_contact(Contact("Anna May", "am@o2.pl", "232000199"))
#     phone_contacts.add_contact(Contact("George Small", "smallg@google.pl", "222999100"))
#     phone_contacts.add_contact(Contact("Paola Big", "bigpaola@poczta.pl", "100200300"))

#     # Wyświetlenie listy kontaktów dostępnej na smartfonie
#     phone_contacts.display_contacts()

# if __name__ == "__main__":
#     main()

# ZADANIE 9________________________________________________________________________________________________________________________________________________________________________
# Obiekt reprezentujący pracownika zawiera następujące dane: imię (name), nazwisko (surname), wiek (age) oraz staż pracy (seniority — liczba przepracowanych lat). 
# Zdefiniuj klasę C, która pozwala utworzyć obiekt. Podaj dane pracownika w momencie tworzenia obiektu, w podanej kolejności. 
# Zdefiniuj reprezentację tekstową obiektu w klasie (czyli metodę __str__), która zawiera ciąg złożony z nazwiska, pierwszej litery imienia oraz stażu pracy. 
# Jeśli pracownik jest pełnoletni (ma co najmniej 18 lat), użyj wielkich liter, w przeciwnym razie małych liter.

# class C:
#     # Konstruktor: przyjmuje dane w kolejności: imię, nazwisko, wiek, staż pracy
#     def __init__(self, name, surname, age, seniority):
#         self.name = name            # imię
#         self.surname = surname      # nazwisko
#         self.age = age                # wiek
#         self.seniority = seniority    # staż pracy (liczba lat)

#     # Reprezentacja tekstowa obiektu: nazwisko + pierwsza litera imienia + staż pracy
#     def __str__(self):
#         # Łączymy nazwisko, pierwszy znak imienia (name[0]) oraz staż pracy
#         text = f"{self.surname}{self.name[0]}{self.seniority}"
#         # Jeśli wiek >= 18 -> wielkie litery, w przeciwnym razie -> małe litery
#         if self.age >= 18:
#             return text.upper()
#         return text.lower()

# def main():
#     emp1 = C("Anna", "May", 17, 7)
#     emp2 = C("George", "Brown", 21, 4)

#     # print() automatycznie wywołuje metodę __str__()
#     print(f'C("Anna","May",17,7) returns "{emp1}"')
#     print(f'C("George","Brown",21,4) returns "{emp2}"')

# if __name__ == "__main__":
#     main()

# ZADANIE 10________________________________________________________________________________________________________________________________________________________________________
# Obiekt zawiera listę współrzędnych punktów na płaszczyźnie jako tablicę dwuwymiarową. Zdefiniuj klasę C, która pozwala utworzyć obiekt. 
# Podaj listę współrzędnych punktów w momencie tworzenia obiektu. W klasie C zdefiniuj metodę m(n), 
# która zwraca True, gdy co najmniej n punktów znajduje się w pierwszej ćwiartce układu współrzędnych (obie współrzędne punktu są większe od 0), albo False w przeciwnym razie.

# class C:
#     # Konstruktor: przyjmuje listę punktów np. [[2, 3], [1, 8], [-6, 4], [3, -7]]
#     def __init__(self, points):
#         self.points = points

#     # Zwraca True, jeśli co najmniej n punktów leży w I ćwiartce (x > 0 oraz y > 0)
#     def m(self, n):
#         count = 0
#         for x, y in self.points:
#             if x > 0 and y > 0:
#                 count += 1
#         return count >= n

# def main():
#     # Tworzenie obiektu z przykładową listą punktów
#     c = C([[2, 3], [1, 8], [-6, 4], [3, -7]])

#     # Punkty w I ćwiartce (x > 0 i y > 0) to [2, 3] oraz [1, 8] -> łącznie są 2 takie punkty
#     print(f"m(2) returns {c.m(2)}")  # 2 >= 2 -> True
#     print(f"m(3) returns {c.m(3)}")  # 2 >= 3 -> False

# if __name__ == "__main__":
#     main()

# ZADANIE 11________________________________________________________________________________________________________________________________________________________________________
# Stadion jest podzielony na sektory, z których każdy oznaczony jest literą. W każdym sektorze znajduje się pewna liczba kibiców.
# Zdefiniuj klasę C, która pozwala utworzyć obiekt reprezentujący stadion wraz z listą sektorów i liczbą kibiców w sektorach. 
# Dane, w postaci słownika, powinny zostać przekazane do obiektu w momencie jego tworzenia. 
# Zdefiniuj w klasie metodę m1(s,n), która pozwala zmienić liczbę kibiców n w sektorze s lub dodać nowy sektor s z podaną liczbą kibiców n. 
# Zdefiniuj w klasie metodę m2(s), która zwraca sumę kibiców w sektorach wymienionych w napisie s.

# class C:
#     # Konstruktor: przyjmuje słownik {sektor: liczba_kibiców}[cite: 15]
#     def __init__(self, sectors):
#         # Kopiujemy słownik, aby nie modyfikować zewnętrznego obiektu poza klasą[cite: 15]
#         self.sectors = dict(sectors)

#     # Zmienia liczbę kibiców n w sektorze s lub dodaje nowy sektor s z liczbą kibiców n[cite: 15]
#     def m1(self, s, n):
#         self.sectors[s] = n

#     # Zwraca sumę kibiców dla sektorów podanych w napisie s (np. "GD")[cite: 15]
#     def m2(self, s):
#         total = 0
#         for sector in s:
#             # Jeśli sektor istnieje w słowniku, dodajemy jego kibiców; jeśli nie (np. "E", "J"), dodajemy 0[cite: 15]
#             total += self.sectors.get(sector, 0)
#         return total

# def main():
#     stadium = C({"A": 120, "D": 150, "G": 90, "K": 110})

#     # Zmiana liczby kibiców w sektorze "G" z 90 na 130[cite: 15]
#     stadium.m1("G", 130)

#     # Suma dla sektorów "G" (130) oraz "D" (150) -> 280[cite: 15]
#     print(f'm2("GD") returns {stadium.m2("GD")}')

#     # Suma dla "K" (110), "E" (brak -> 0) oraz "J" (brak -> 0) -> 110[cite: 15]
#     print(f'm2("KEJ") returns {stadium.m2("KEJ")}')

# if __name__ == "__main__":
#     main()