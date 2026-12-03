#!/usr/bin/env bash
# Najważniejsze komendy Uniksa/Linuksa. To ściąga, nie skrypt do uruchamiania.
# (Każdą linię możesz wkleić do terminala osobno.)

# --- gdzie jestem / poruszanie się -------------------------------------------
pwd                 # print working directory: wypisuje bieżący katalog
ls                  # lista plików
ls -l               # format długi: uprawnienia, właściciel, rozmiar, data
ls -la              # to samo plus pliki ukryte (zaczynające się od kropki)
cd katalog          # wejdź do katalogu
cd ..               # katalog wyżej (rodzic)
cd ~                # katalog domowy (samo "cd" robi to samo)
cd -                # wróć do poprzedniego katalogu

# --- tworzenie, kopiowanie, usuwanie -----------------------------------------
mkdir zaj_1         # utwórz katalog (z zajęć 2)
mkdir -p a/b/c      # utwórz całą ścieżkę naraz
touch plik.py       # utwórz pusty plik (albo zaktualizuj datę modyfikacji)
cp zrodlo cel       # kopiuj plik (cp -r dla katalogów)
mv stary nowy       # przenieś albo zmień nazwę
rm plik             # usuń plik. NIE MA KOSZA!
rm -r katalog       # usuń katalog rekurencyjnie (ostrożnie)
rmdir katalog       # usuń PUSTY katalog

# --- oglądanie plików --------------------------------------------------------
cat plik.txt        # wypisz cały plik
less plik.txt       # przeglądaj stronami (q = wyjście, / = szukaj)
head -n 5 plik.txt  # pierwsze 5 linii
tail -n 5 plik.txt  # ostatnie 5 linii
wc plik.txt         # liczba linii, słów, bajtów (wc -l = tylko linie)
grep slowo plik.txt # linie zawierające "slowo" (-i bez rozróżniania wielkości, -c zlicz)
sort plik.txt       # posortuj linie (sort -n numerycznie)
uniq                # usuń powtórzenia SĄSIEDNICH linii (więc najpierw sort)

# --- echo i wildcardy (globbing), z zajęć 3 ----------------------------------
echo Hello          # wypisz tekst
echo ./*.py         # shell rozwija * do listy plików .py, np. ./task1.py ./task2.py
ls *.txt            # * = dowolny ciąg znaków, ? = dokładnie jeden znak

# --- przekierowania i potoki -------------------------------------------------
ls > lista.txt      # wyjście do pliku (nadpisuje)
ls >> lista.txt     # dopisz na koniec pliku
sort < dane.txt     # wejście z pliku
cat plik | wc -l    # potok: wyjście jednej komendy idzie na wejście drugiej
tr -s ' ' '\n' < ../dane/ulysses.txt | sort | uniq -c | sort -n | tail  # najczęstsze słowa

# --- uruchamianie programów w Pythonie ---------------------------------------
python3 skrypt.py arg1 arg2     # argumenty trafiają do sys.argv
chmod +x skrypt.py              # nadaj prawo wykonywania (x)
./skrypt.py arg1                # uruchom bezpośrednio; wymaga linii shebang:
                                #   #! /usr/bin/env python3
python3                         # interaktywny interpreter (REPL), wyjście: exit() albo Ctrl-D
echo $?                         # kod wyjścia ostatniej komendy (0 = sukces)

# --- pomoc i przydatne skróty ------------------------------------------------
man ls              # podręcznik komendy (q = wyjście)
ls --help           # krótka pomoc
# Tab      = dopełnianie nazw plików i komend
# Strzałki = historia komend; Ctrl-R = szukaj w historii
# Ctrl-C   = przerwij działający program; Ctrl-D = koniec wejścia (EOF)
