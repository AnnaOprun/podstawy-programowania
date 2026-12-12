# ZADANIE 1________________________________________________________________________________________________________________________________________________________________________
# Programowanie funkcyjne (Functional programming, FP) to paradygmat programowania, który traktuje obliczenia jako wyznaczanie wartości funkcji matematycznych 
# i unika zmiany stanu oraz mutowalnych danych. Kładzie nacisk na używanie funkcji czystych, niezmienności (immutability) oraz funkcji wyższego rzędu. 
# Programowanie funkcyjne ma charakter bardziej deklaratywny niż imperatywny, co oznacza, że skupia się na tym, co należy osiągnąć, a nie na tym, jak to zrobić krok po kroku.

# W programowaniu funkcyjnym funkcje traktuje się jako obiekty pierwszej klasy (first-class citizens), co oznacza, że można je przypisywać do zmiennych, 
# przekazywać jako argumenty i zwracać z innych funkcji. Ułatwia to tworzenie kodu modułowego, wielokrotnego użytku i łatwego do łączenia.
# Kluczowe pojęcia programowania funkcyjnego:

#           Funkcje czyste (Pure Functions): funkcja czysta to taka funkcja, której wynik zależy wyłącznie od jej wartości wejściowych i która nie wywołuje efektów ubocznych 
#                                            (nie modyfikuje żadnego zewnętrznego stanu ani zmiennych). Dla tych samych danych wejściowych funkcja czysta zawsze zwróci ten sam wynik.

#           Niezmienność (Immutability): dane traktuje się jako niezmienne, co oznacza, że po utworzeniu nie można ich zmieniać. 
#                                        Zamiast modyfikować istniejące dane, tworzy się nowe struktury danych.

#           Funkcje wyższego rzędu (Higher-Order Functions): funkcja wyższego rzędu to funkcja, która przyjmuje jedną lub więcej funkcji jako argumenty, 
#                                                            zwraca funkcję albo robi obie te rzeczy naraz. Pozwala to składać funkcje, używać ich wielokrotnie 
#                                                            i przekazywać jak każde inne dane.

#           Funkcje pierwszej klasy (First-Class Functions): funkcje są pełnoprawnymi obiektami pierwszej klasy, więc można traktować je jak zmienne — przekazywać jako argumenty, 
#                                                            zwracać z funkcji oraz przechowywać w strukturach danych.

#           Rekurencja (Recursion): zamiast stosować pętle, programowanie funkcyjne często opiera iterację na rekurencji. 
#                                   Rekurencja pozwala funkcji wywoływać samą siebie aż do spełnienia warunku bazowego.

# ZADANIE 2________________________________________________________________________________________________________________________________________________________________________
# Python nie jest językiem czysto funkcyjnym; jest językiem wieloparadygmatowym, co oznacza, że wspiera programowanie funkcyjne, obiektowe oraz proceduralne. 
# Mimo to Python udostępnia kilka mechanizmów umożliwiających stosowanie technik programowania funkcyjnego, takich jak:

#           funkcje pierwszej klasy (first-class functions),
#           funkcje wyższego rzędu (higher-order functions), takie jak map(), filter() oraz reduce(),
#           funkcje lambda (lambda functions, czyli funkcje anonimowe).