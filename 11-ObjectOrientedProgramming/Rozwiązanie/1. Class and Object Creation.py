# ZADANIE 1________________________________________________________________________________________________________________________________________________________________________
# Plik student.py zawiera definicję klasy zawierającej atrybuty opisujące studenta. 
# Zmodyfikuj klasę, dodając trzeci atrybut. Następnie wprowadź zmiany w programie, dodając trzeciego studenta.
# Przypisz wszystkim studentom wartości wszystkich dostępnych atrybutów. Na koniec wypisz informacje o wszystkich studentach.

# # Definicja klasy Student (szablon opisujący każdego studenta)
# class Student():
#     # Konstruktor: wywołuje się automatycznie przy tworzeniu nowego obiektu Student()
#     def __init__(self):
#         # Atrybuty obiektu (domyślne wartości dla każdego nowo utworzonego studenta)
#         self.name = ""    # imię studenta (tekst)
#         self.age = 0      # wiek studenta (liczba całkowita)
#         self.major = ""   # kierunek studiów (nowy, trzeci atrybut)

# # Główna funkcja programu
# def main():
#     # Tworzenie trzech osobnych obiektów (instancji) na podstawie klasy Student
#     student1 = Student()
#     student2 = Student()
#     student3 = Student()  # trzeci obiekt dodany zgodnie z zadaniem

#     # Przypisywanie wartości atrybutów dla pierwszego studenta (każdy obiekt ma własne dane)
#     student1.name = "Dominic"
#     student1.age = 19
#     student1.major = "Computer Science"

#     # Przypisywanie wartości atrybutów dla drugiego studenta
#     student2.name = "Olivia"
#     student2.age = 21
#     student2.major = "Mathematics"

#     # Przypisywanie wartości atrybutów dla trzeciego studenta
#     student3.name = "Lucas"
#     student3.age = 20
#     student3.major = "Data Science"

#     # Wypisanie nagłówka listy w konsoli
#     print('LIST OF STUDENTS')
#     print('================')

#     # Wypisanie danych wszystkich studentów za pomocą f-stringów
#     print(f'{student1.name}, {student1.age} years old, {student1.major}')
#     print(f'{student2.name}, {student2.age} years old, {student2.major}')
#     print(f'{student3.name}, {student3.age} years old, {student3.major}')

# # Uruchomienie main() tylko wtedy, gdy ten plik jest uruchamiany bezpośrednio (a nie importowany jako moduł)
# if __name__ == "__main__":
#     main()

# ZADANIE 2________________________________________________________________________________________________________________________________________________________________________
# Klasa Square reprezentuje obiekty opisujące figurę geometryczną (kwadrat). Uzupełnij klasę, dodając metodę obliczającą obwód kwadratu. 
# Następnie napisz program, który tworzy dwa kwadraty o bokach odpowiednio 4 i 6. Oblicz pola oraz obwody tych kwadratów i wypisz wyniki.

# class Square:
#     # Konstruktor: przyjmuje długość boku 'a' i zapisuje ją jako atrybut obiektu
#     def __init__(self, a):
#         self.a = a  # długość boku kwadratu

#     # Metoda obliczająca pole kwadratu: a * a
#     def area(self):
#         return self.a * self.a

#     # Nowa metoda obliczająca obwód kwadratu: 4 * a
#     def perimeter(self):
#         return 4 * self.a


# # Tworzenie dwóch obiektów klasy Square o bokach 4 i 6
# square1 = Square(4)
# square2 = Square(6)

# print("Kwadrat o boku 4:")
# print(f"Pole wynosi {square1.area()}, obwód wynosi {square1.perimeter()}")

# print("Kwadrat o boku 6:")
# print(f"Pole wynosi {square2.area()}, obwód wynosi {square2.perimeter()}")

# ZADANIE 3________________________________________________________________________________________________________________________________________________________________________
# Plik taxi.py zawiera definicję klasy opisującej przejazdy taksówką. Uzupełnij klasę, dodając metodę print_receipt(self), która wypisuje paragon. 
# Powinien on zawierać wszystkie informacje o przejeździe: dystans (distance), stawkę (rate_per_km) oraz opłatę (fare). 
# Następnie napisz program, w którym tworzysz dwa obiekty reprezentujące dwa różne przejazdy taksówką. Oblicz opłaty za oba przejazdy i wypisz paragony.

# class TaxiRide:
#     # Konstruktor: ustawia stawkę za km oraz początkowe wartości dystansu i opłaty
#     def __init__(self, rate_per_km):
#         self.rate_per_km = rate_per_km  # stawka w € (np. 2)
#         self.distance = 0               # dystans w km (na start 0)
#         self.fare = 0                   # opłata za przejazd (na start 0)

#     # Metoda obliczająca opłatę na podstawie przekazanego dystansu
#     def calculate_fare(self, distance):
#         self.distance = distance                          # zapisanie dystansu w obiekcie
#         self.fare = self.distance * self.rate_per_km      # obliczenie i zapisanie opłaty

#     # Nowa metoda wypisująca paragon ze wszystkimi informacjami o przejeździe
#     def print_receipt(self):
#         print("=== PARAGON ZA PRZEJAZD ===")
#         print(f"Dystans: {self.distance} km")
#         print(f"Stawka:  {self.rate_per_km} €/km")
#         print(f"Opłata:  {self.fare} €")
#         print("============================")


# def main():
#     # Tworzenie pierwszego przejazdu (stawka 2 €/km, dystans 12 km)
#     ride1 = TaxiRide(2)
#     ride1.calculate_fare(12)
#     ride1.print_receipt()

#     print()

#     # Tworzenie drugiego przejazdu (stawka 2.5 €/km, dystans 8 km)
#     ride2 = TaxiRide(2.5)
#     ride2.calculate_fare(8)
#     ride2.print_receipt()

# if __name__ == "__main__":
#     main()

# ZADANIE 4________________________________________________________________________________________________________________________________________________________________________
# Klasa zawarta w pliku socialmedia.py modeluje profil w mediach społecznościowych, pozwalając użytkownikom dodawać posty i wyświetlać swoją oś czasu. 
# Dodaj do klasy metodę display_timeline(self), która wypisuje nazwę użytkownika wraz z listą postów. Ponumeruj elementy listy.

# class SocialMediaProfile:
#     # Konstruktor: zapisuje nazwę użytkownika i tworzy pustą listę na jego posty
#     def __init__(self, username):
#         self.username = username  # nazwa użytkownika
#         self.posts = []           # lista postów przypisana do konkretnego profilu

#     # Metoda dodająca nowy post do listy i informująca o tym w konsoli
#     def add_post(self, content):
#         self.posts.append(content)
#         print(f"Użytkownik {self.username} dodał nowy post: {content}")

#     # Metoda wypisująca nazwę użytkownika oraz ponumerowaną listę jego postów
#     def display_timeline(self):
#         print(f"\n=== Oś czasu użytkownika: {self.username} ===")
       
#         for index, post in enumerate(self.posts, start=1):  # enumerate(..., start=1) numeruje elementy od 1 (1., 2., 3., ...)
#             print(f"{index}. {post}")

# def main():
#     # Tworzenie użytkownika 'johndoe'
#     user = SocialMediaProfile("johndoe")

#     # Dodawanie postów z polecenia zadania
#     user.add_post("Hello, world!")
#     user.add_post("Had a great day at the park!")
#     user.add_post("What's up, Natalie? How are you?")

#     # Wyświetlenie nazwy użytkownika i ponumerowanej listy postów
#     user.display_timeline()

# if __name__ == "__main__":
#     main()

# ZADANIE 5________________________________________________________________________________________________________________________________________________________________________
# Klasa Book, dostępna w pliku book.py, zawiera zestaw atrybutów i metod opisujących książkę. 
# Wprowadź zmiany tak, aby klasa zawierała również informację o cenie książki, którą można podać przy jej tworzeniu (podaj cenę 48). 
# Wypisz informację o cenie razem z pozostałymi wypisywanymi danymi.

# class Book():
#     # Konstruktor: przyjmuje tytuł, autora, liczbę stron oraz cenę przy tworzeniu obiektu
#     def __init__(self, title, author, pages, price):
#         self.title = title          # tytuł książki
#         self.author = author        # autor książki
#         self.pages = pages          # liczba stron
#         self.price = price          # nowa cecha: cena książki
#         self.current_page = 1       # aktualna strona (domyślnie 1)
#         self.is_open = False        # czy książka jest otwarta (domyślnie False)

#     # Otwiera książkę
#     def open(self):
#         self.is_open = True

#     # Zamyka książkę
#     def close(self):
#         self.is_open = False

#     # Zmienia numer bieżącej strony
#     def change_page(self, page):
#         self.current_page = page

#     # Wyświetla informacje o książce (w tym cenę)
#     def display_info(self):
#         print(f"Moja ulubiona książka to {self.title}.")
#         print(f"Napisał(a): {self.author}.")
#         print(f"Książka ma {self.pages} stron.")
#         print(f"Cena: {self.price} zł.")
#         if self.is_open:
#             print(f"Właśnie czytam tę książkę, strona {self.current_page}.")
#         else:
#             print("Przeczytam tę książkę później.")

# def main():
#     # Tworzenie obiektu na podstawie klasy Book z podaną ceną 48
#     favourite_book = Book(
#         "Harry Potter and the Philosopher's Stone",
#         "J. K. Rowling",
#         223,
#         48
#     )

#     # Zmiana stanu obiektu i wyświetlenie informacji
#     favourite_book.open()
#     favourite_book.change_page(15)
#     favourite_book.display_info()
#     favourite_book.close()

# if __name__ == "__main__":
#     main()

# ZADANIE 5________________________________________________________________________________________________________________________________________________________________________
# Wskaż co najmniej 3 stany oraz 3 zachowania swojego smartfona. Następnie dla wymienionych stanów i zachowań utwórz klasę z atrybutami i metodami. 
# Staraj się używać czasowników w nazwach metod, ponieważ opisują one czynności. Na koniec utwórz obiekt smartfona, wywołaj jego metody i wyświetl właściwości obiektu.

# class Phone():
#     # Konstruktor: ustawia początkowe atrybuty smartfona
#     def __init__(self, brand, battery_level=100, is_locked=True):
#         self.brand = brand                  # marka telefonu
#         self.battery_level = battery_level  # poziom baterii (0-100%)
#         self.is_locked = is_locked          # stan blokady ekranu

#     # Metoda odblokowująca telefon
#     def unlock(self):
#         self.is_locked = False
#         print("Telefon został odblokowany.")

#     # Metoda ładująca baterię (maksymalnie do 100%)
#     def charge(self, amount):
#         if amount > 0:
#             self.battery_level = min(100, self.battery_level + amount)
#             print(f"Naładowano baterię. Aktualny poziom: {self.battery_level}%.")

#     # Metoda symulująca używanie telefonu (np. 1% baterii na każde 2 minuty)
#     def use_app(self, minutes):
#         if self.is_locked:
#             print("Najpierw odblokuj telefon!")
#             return
#         used = minutes // 2
#         self.battery_level = max(0, self.battery_level - used)
#         print(f"Korzystano z aplikacji przez {minutes} min. Pozostało baterii: {self.battery_level}%.")

#     # Metoda wyświetlająca aktualne właściwości (stan) obiektu
#     def show_info(self):
#         status_blokady = "zablokowany" if self.is_locked else "odblokowany"
#         print("=== INFORMACJE O SMARTFONIE ===")
#         print(f"Marka: {self.brand}")
#         print(f"Poziom baterii: {self.battery_level}%")
#         print(f"Stan ekranu: {status_blokady}")

# def main():
#     # Tworzenie obiektu smartfona
#     my_phone = Phone("Samsung", battery_level=65, is_locked=True)

#     # Wywołanie metod zmieniających stan obiektu
#     my_phone.unlock()
#     my_phone.use_app(20)
#     my_phone.charge(15)

#     # Wyświetlenie właściwości obiektu
#     my_phone.show_info()

# if __name__ == "__main__":
#     main()