class TV:
    # Konstruktor: ustawia stan początkowy telewizora [zad. 1, 2, 4]
    def __init__(self):
        self.is_on = False       # [zad. 1] czy telewizor jest włączony (domyślnie False)
        self.channel_no = 1      # [zad. 2] aktualny numer kanału (domyślnie 1)
        self.channels = []       # [zad. 4] lista dostępnych kanałów (na start pusta)
        self.volume = 0          # [zad. 6 / głośność] poziom głośności w zakresie 0..10 (domyślnie 0)

    # [zad. 1] Włącza telewizor
    def turn_on(self):
        self.is_on = True

    # [zad. 1] Wyłącza telewizor
    def turn_off(self):
        self.is_on = False

    # [zad. 3] Ustawia nowy numer kanału telewizyjnego
    def set_channel(self, new_channel_no):
        self.channel_no = new_channel_no

    # [zad. 4] Ustawia listę dostępnych kanałów w telewizorze
    def set_channels(self, channels_list):
        self.channels = channels_list

    # [zad. 4] Wypisuje ponumerowaną listę dostępnych kanałów
    def show_channels(self):
        print("Lista kanałów:")
        if not self.channels:
            print("  (brak zaprogramowanych kanałów)")
        else:
            for index, channel in enumerate(self.channels, start=1):
                print(f"{index}. {channel}")

    # [zad. 6 / głośność] Zwiększa głośność o 1, ale nie powyżej 10
    def increase_volume(self):
        if self.volume < 10:
            self.volume += 1

    # [zad. 6 / głośność] Zmniejsza głośność o 1, ale nie poniżej 0
    def decrease_volume(self):
        if self.volume > 0:
            self.volume -= 1

    # [zad. 1, 2, 5, 6 / głośność] Wypisuje status telewizora
    def show_status(self):
        if self.is_on:
            # [zad. 5] Sprawdzamy, czy numer kanału mieści się na liście dostępnych kanałów
            if 1 <= self.channel_no <= len(self.channels):
                channel_name = self.channels[self.channel_no - 1]  # [zad. 5] pobranie nazwy kanału
                print(
                    f"Telewizor jest włączony, kanał {self.channel_no} ({channel_name}), "  # [zad. 2, 5]
                    f"głośność: {self.volume}"  # [zad. 6 / głośność]
                )
            else:
                print(
                    f"Telewizor jest włączony, kanał {self.channel_no}, "  # [zad. 2, 5] sam numer bez nazwy
                    f"głośność: {self.volume}"  # [zad. 6 / głośność]
                )
        else:
            print("Telewizor jest wyłączony")  # [zad. 1, 2]

