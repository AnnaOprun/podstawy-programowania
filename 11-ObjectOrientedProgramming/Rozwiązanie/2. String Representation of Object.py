# ZADANIE 1________________________________________________________________________________________________________________________________________________________________________
# W Pythonie __str__() to specjalna metoda służąca do określenia, jak obiekt ma być reprezentowany w postaci napisu (string). 
# Metoda ta jest wywoływana, gdy użyjesz funkcji str() lub print() na instancji klasy. Pozwala kontrolować czytelną dla człowieka tekstową reprezentację Twoich obiektów.
# Metoda __str__() powinna zwracać napis (return), który stanowi czytelną lub sensowną reprezentację obiektu. 
# Jest używana głównie do wyświetlania obiektu użytkownikom. Gdy przekażesz obiekt do str() lub print(), 
# Python wewnętrznie wywołuje __str__(), aby uzyskać tekstową reprezentację obiektu. Zobacz przykład poniżej, a następnie uruchom ten program.

# class Car:
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year

#     def __str__(self):
#         return f"{self.year} {self.brand} {self.model}"

# # Tworzenie instancji klasy Car
# my_car = Car("Toyota", "Corolla", 2021)

# # Wypisanie obiektu
# print(my_car)  # Wynik: 2021 Toyota Corolla

# ZADANIE 2________________________________________________________________________________________________________________________________________________________________________
# Utwórz klasę reprezentującą utwory muzyczne. Zdefiniuj konstruktor klasy, który pozwala ustawić początkowe wartości utworu (wykonawca, tytuł utworu, album, rok) 
# podczas tworzenia obiektu. Uzupełnij klasę o metodę __str__ zwracającą dane utworu jako napis (string) w podanym niżej formacie (4 linie). 
# Następnie utwórz dwa obiekty reprezentujące dwa utwory muzyczne i wypisz ich dane.

# class Song:
#     # Konstruktor: ustawia początkowe dane utworu przy tworzeniu obiektu
#     def __init__(self, artist, title, album, year):
#         self.artist = artist 
#         self.title = title  
#         self.album = album    
#         self.year = year    

#     # Metoda specjalna __str__: zwraca gotowy napis (4 linie) używany m.in. przez print()
#     def __str__(self):
#         return (
#             f"Performer: {self.artist}\n"
#             f"Title:     {self.title}\n"
#             f"Album:     {self.album}\n"
#             f"Year:      {self.year}"
#         )

# # Tworzenie dwóch obiektów reprezentujących dwa utwory muzyczne
# song1 = Song("Ed Sheeran", "Hearts Don't Break Around Here", "Divide", 2017)
# song2 = Song("Queen", "Bohemian Rhapsody", "A Night at the Opera", 1975)

# # Wypisanie danych obu utworów (print automatycznie wywołuje __str__())
# print(song1)
# print()  # pusta linia między utworami, jak w przykładowym wyniku
# print(song2)
