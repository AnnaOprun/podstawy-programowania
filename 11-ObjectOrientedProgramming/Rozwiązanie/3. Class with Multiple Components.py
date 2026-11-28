# ZADANIE 1________________________________________________________________________________________________________________________________________________________________________
# W pliku tv.py utwórz klasę TV opisującą telewizor. Klasa powinna zawierać jeden atrybut logiczny (boolean) o nazwie is_on, określający, czy telewizor jest włączony. 
# Początkowo telewizor jest wyłączony. Dodaj w klasie metody turn_on() oraz turn_off(), aby odpowiednio włączać i wyłączać telewizor. Dodaj także metodę show_status(), 
# aby wypisywać, czy telewizor jest włączony, czy wyłączony. Następnie w pliku tv_show.py napisz główny program, w którym spróbuj utworzyć i użyć telewizora. 
# Przykładowy komunikat:  TV is on
# Następnie spróbuj użyć telewizora w programie:

# Plik 'tv.py'

# from tv import TV

# def main():
#     # i. Utworzenie obiektu telewizora
#     my_tv = TV()

#     # ii. Pokazanie początkowego statusu (powinien być wyłączony)
#     my_tv.show_status()

#     # iii. Włączenie telewizora
#     my_tv.turn_on()

#     # iv. Pokazanie statusu po włączeniu
#     my_tv.show_status()

#     # v. Wyłączenie telewizora
#     my_tv.turn_off()

#     # vi. Pokazanie statusu po wyłączeniu
#     my_tv.show_status()

# if __name__ == "__main__":
#     main()

# ZADANIE 2________________________________________________________________________________________________________________________________________________________________________
# W klasie TV dodaj atrybut channel_no wskazujący numer aktualnego kanału telewizyjnego wyświetlanego przez telewizor. 
# Początkowo telewizor jest ustawiony na kanał 1. Zmodyfikuj metodę show_status(), aby wypisywała również numer kanału telewizyjnego, ale tylko wtedy, gdy telewizor jest włączony.
# Następnie spróbuj użyć telewizora. Wypisz status telewizora zarówno po włączeniu, jak i po wyłączeniu. Sprawdź, czy numer kanału jest wypisywany tylko wtedy, 
# gdy telewizor jest włączony.

# from tv import TV

# def main():
#     # Tworzenie telewizora (domyślnie wyłączony, kanał 1)
#     my_tv = TV()

#     # Status przy wyłączonym telewizorze (nie pokazuje kanału)
#     my_tv.show_status()

#     # Włączenie telewizora i sprawdzenie statusu (pokazuje kanał 1)
#     my_tv.turn_on()
#     my_tv.show_status()

#     # Ponowne wyłączenie telewizora i sprawdzenie statusu
#     my_tv.turn_off()
#     my_tv.show_status()

# if __name__ == "__main__":
#     main()

# ZADANIE 3________________________________________________________________________________________________________________________________________________________________________
# Dodaj w klasie TV metodę set_channel(new_channel_no), aby ustawiać numer kanału telewizyjnego.

# from tv import TV

# def main():
#     # i. Utworzenie telewizora
#     my_tv = TV()

#     # ii. Pokazanie statusu (wyłączony)
#     my_tv.show_status()

#     # iii. Włączenie telewizora
#     my_tv.turn_on()

#     # iv. Pokazanie statusu (włączony, kanał 1)
#     my_tv.show_status()

#     # v. Zmiana kanału na 5
#     my_tv.set_channel(5)

#     # vi. Pokazanie statusu (włączony, kanał 5)
#     my_tv.show_status()

#     # vii. Wyłączenie telewizora
#     my_tv.turn_off()

#     # viii. Pokazanie statusu (wyłączony, bez numeru kanału)
#     my_tv.show_status()

# if __name__ == "__main__":
#     main()

# ZADANIE 4________________________________________________________________________________________________________________________________________________________________________
# W klasie TV dodaj atrybut channels zawierający listę nazw dostępnych kanałów telewizyjnych (użyj tablicy / listy w Pythonie). 
# Początkowo lista powinna być pusta (telewizor niezaprogramowany, brak dostępnych kanałów). Dodaj w klasie TV metody set_channels(channels_list) oraz show_channels(), 
# które pozwalają ustawić kanały w telewizorze i wypisać listę dostępnych kanałów.

# from tv import TV

# def main():
#     # i. Utworzenie telewizora
#     my_tv = TV()

#     # ii. Pokazanie statusu (wyłączony)
#     my_tv.show_status()

#     # iii. Włączenie telewizora
#     my_tv.turn_on()

#     # iv. Pokazanie statusu (włączony, kanał 1)
#     my_tv.show_status()

#     # v. Wyświetlenie listy dostępnych kanałów (na początku pusta)
#     my_tv.show_channels()

#     # vi. Ustawienie kanałów telewizora
#     my_tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery"])

#     # vii. Ponowne wyświetlenie listy dostępnych kanałów
#     my_tv.show_channels()

#     # viii. Pokazanie statusu telewizora
#     my_tv.show_status()

#     # ix. Wyłączenie telewizora
#     my_tv.turn_off()

# if __name__ == "__main__":
#     main()

# ZADANIE 5________________________________________________________________________________________________________________________________________________________________________
# W klasie TV wprowadź zmiany w metodzie show_status(), tak aby wypisywała nie tylko numer wybranego kanału, ale również jego nazwę. 
# Gdy wybrany numer kanału przekracza listę dostępnych kanałów, nazwa kanału nie jest wyświetlana.
# TV is on, channel 4 (TVN)   Następnie spróbuj użyć telewizora. Ustaw co najmniej 7 kanałów (siedem stacji telewizyjnych), 
# zmień numery kanałów kilka razy i wypisuj status telewizora za każdym razem.  

# from tv import TV

# def main():
#     # Tworzenie i włączenie telewizora
#     my_tv = TV()
#     my_tv.turn_on()

#     # Ustawienie co najmniej 7 kanałów
#     my_tv.set_channels([
#         "TVP1",
#         "TVP2",
#         "Polsat",
#         "TVN",
#         "Filmbox",
#         "Discovery",
#         "BBC Earth"
#     ])

#     # Kilkukrotna zmiana kanałów i wypisywanie statusu za każdym razem
#     my_tv.set_channel(1)
#     my_tv.show_status()

#     my_tv.set_channel(4)
#     my_tv.show_status()

#     my_tv.set_channel(7)
#     my_tv.show_status()

#     # Numer 9 przekracza listę 7 kanałów -> wypisze sam numer kanału bez nazwy
#     my_tv.set_channel(9)
#     my_tv.show_status()

# if __name__ == "__main__":
#     main()

# ZADANIE 6________________________________________________________________________________________________________________________________________________________________________
# W klasie TV dodaj obsługę regulacji głośności w zakresie od 0 do 10. Początkowa wartość poziomu głośności wynosi 0. 
# Dodaj dwie metody pozwalające zwiększać i zmniejszać poziom głośności telewizora o 1. Pamiętaj, że nie można zwiększyć ani zmniejszyć głośności poza określony zakres. 
# Wyświetlaj aktualny poziom głośności w metodzie show_status(). Następnie sprawdź działanie telewizora, regulując i wyświetlając jego poziom głośności.

# from tv import TV

# def main():
#     my_tv = TV()
#     my_tv.turn_on()
#     my_tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery", "BBC Earth"])
#     my_tv.set_channel(4)

#     # Sprawdzenie głośności na starcie (powinno być 0)
#     my_tv.show_status()

#     # Próba zejścia poniżej 0 (powinna zostać na 0)
#     my_tv.decrease_volume()
#     my_tv.show_status()

#     # Kilkukrotne zwiększenie głośności
#     for _ in range(12):
#         my_tv.increase_volume()
#     # Mimo 12 wywołań głośność zatrzyma się na 10
#     my_tv.show_status()

#     # Zmniejszenie głośności
#     my_tv.decrease_volume()
#     my_tv.decrease_volume()
#     my_tv.show_status()

# if __name__ == "__main__":
#     main()