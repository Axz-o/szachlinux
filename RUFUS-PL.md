# SzachLinux na pendrivie 500 MB

Obraz ma 187 695 104 bajty. Potrzebujesz pendrive’a, którego zawartość możesz skasować. Samo skopiowanie pliku ISO na pendrive nie wystarczy.

1. Zrób kopię potrzebnych plików z pendrive’a. Odłącz pozostałe pamięci USB, żeby nie pomylić urządzeń.
2. Pobierz [Rufusa](https://rufus.ie/pl/). W polu **Urządzenie** sprawdź nazwę i pojemność pendrive’a. Jeśli nie masz pewności, przerwij.
3. Kliknij **WYBIERZ** i wskaż plik [SzachLinux-0.1.0-amd64.iso](https://github.com/Axz-o/szachlinux/releases/download/v0.1.0/SzachLinux-0.1.0-amd64.iso).
4. Kliknij **START**. Gdy pojawi się wybór sposobu zapisu obrazu hybrydowego, wybierz **tryb obrazu DD**. Właśnie taki układ bajtów przetestowano w QEMU. Przed potwierdzeniem jeszcze raz sprawdź urządzenie. **Rufus usunie jego dotychczasową zawartość.**
5. Zaczekaj na zakończenie zapisu. Jeśli Windows zaproponuje formatowanie, anuluj. Bezpiecznie wysuń pendrive.
6. Na komputerze, na którym masz zgodę na uruchamianie systemu z USB, otwórz jednorazowe menu startowe. Klawisz zależy od producenta, często jest to F12, F11, Esc lub F9. Wybierz pozycję USB UEFI x64 albo Legacy USB. Nie zmieniaj ustawień rozruchu Windows.
7. Poczekaj na pulpit. Na wolnym USB przez pewien czas ekran może pozostać czarny. Przy problemach z obrazem w UEFI wybierz **Compatibility graphics**, a w BIOS wpisz **safe** i naciśnij Enter. Tryb tekstowy jest dostępny jako **Text console** lub **text**.

**Ważne przed lekcją** — obraz nie obsługuje Secure Boot. Jeżeli szkoła wymaga Secure Boot albo blokuje rozruch z USB, poproś nauczyciela o dopuszczony komputer lub użyj maszyny wirtualnej. Nie zmieniaj samodzielnie zabezpieczeń szkolnego sprzętu. Przetestuj pendrive wcześniej, jeśli masz taką możliwość.

## Pokaz w minutę

- Naciśnij Esc, potem **Win + Enter**. Wpisz `fetch`, `uname -a`, `free -m` i `mount`.
- Naciśnij **Win + E**. Otwórz **Documents → gambit.py** i naciśnij **F5**. Python narysuje szachownicę w terminalu.
- **Win + D** pokazuje tapetę. Prawy przycisk na pulpicie otwiera menu aplikacji. **Win + spacja** ponownie otwiera ekran powitalny.
- Zakończ przez **Win + Esc → Power off**. Cała sesja działa w pamięci RAM. Po wyłączeniu komputera zmiany znikną.

[Opis trybów zapisu w dokumentacji Rufusa](https://github.com/pbatard/rufus/wiki/FAQ#why-doesnt-rufus-recommend-dd-mode-over-iso-mode-for-isohybrid-images-surely-dd-is-better)

## Test w oknie bez pendrive’a

Na tym komputerze kliknij dwukrotnie `Uruchom-SzachLinux.cmd`. Na innym komputerze potrzebujesz WSL2 z obsługą okien WSLg, Ubuntu 26.04, bibliotek GTK 3 oraz Pythona 3.11 lub nowszego. Po pobraniu źródeł z GitHuba umieść plik ISO w folderze `dist`. Pierwsze uruchomienie na nowym komputerze wymaga połączenia z internetem do pobrania narzędzi QEMU. Wirtualna maszyna ma 2 GB RAM i nie korzysta z dysków fizycznych.
