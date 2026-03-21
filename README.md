# Laboratorium 1 - Test Driven Development
Aplikacja napisana w języku Python, realizująca podejście **Test Driven Development** dla zagadnienia kalkulatora **Kata String Calculator**.

Aplikacja `selenium_tests.py` wykorzystująca framework **Selenium** sprawdzająca czy przycisk **Wyczyść** poprawnie czyści zawartość pól formularza logowania w systemie USOS.

## Testy jednostkowe
Do programu zostały zaimplementowane testy jednostkowe za pomocą bilbioteki **unittest**.

Testy zostały ułożone według zasady Arrange, Act i Assert.

Zaimplementowane testy sprawdzają funkcjonalności programu:
* Jeżeli użytkownik nie podał żadnych liczb, program zwróci 0.
* Jeżeli użytkownik podał tylko jedną liczbę, zostaje zwrócona ona sama.
* Jeżeli użytkownik podał wiele liczb, program zwraca poprawny wynik.
* Jeżeli użytkownik podał liczbę o formacie zmiennoprzecinkowym, program zwraca błąd `ValueError`.
* Jeżeli użytkownik podał liczbę ujemną, program zwraca błąd `ValueError`.
* Jeżeli użytkownik jako separatora między liczbami użył znaku nowej linii, program zwraca poprawny wynik.
* Jeżeli użytkownik użył między liczbami kilku separatora pod rząd, program zwraca błąd `ValueError`.

Testy można uruchomić z konsoli przy pomocy polecenia:
```
python -m unittest test.py
```

## Opis działania
Testy jednostkowe utworzone wewnątrz pliku `test.py` zgodnie z zasadą rozwijania oprogramowania TDD, stanowią podstawę do implementacji funkcji `Add()`, znajdującej się wewnątrz pliku `my_code.py`, która realizuje funkcjonalność dodawania zgodnie z zasadami kalkulatora **Kata String Calculator**.

### Testy Selenium
Przy pomocy frameworku **Selenium** pole login wypełniane jest tekstem, następnie wywoływana jest akcja związana z kliknięciem przycisku **Wyczyść**, a następnie sprawdzana jest jego zarartość.

Jeżeli pole login po wywołaniu kliknięcia na przycisku **Wyczyść** jest puste, testy przechodzą prawidłowo.

## Uruchomienie projektu
Aby uruchomić program należy w kodzie programu `my_code.py` wywołać funkcję `Add()` z odpowiednimi argumentami, a następnie wywołać w konsoli polecenie:
```
python my_code.py
```

Aby uruchomić testy poprawności czyszczenia pól logowania formularza logowania w systemie USOS należy w konsoli wywołać polecenia:
```
python -m unittest selenium_tests.py
```
