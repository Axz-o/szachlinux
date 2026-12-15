# SzachLinux 0.2.0 · Gambit

Play chess offline with a second person. Open **Play chess** on Welcome, click the gold rook next to Files or type `chess` in Terminal. Select a piece to highlight legal destinations. The game tracks moves, checks and checkmate.

- **F** rotates the board. **Ctrl+Z** takes back a move. **Ctrl+N** starts another game.
- **Ctrl+S** saves a PGN in Documents. Open it in Editor to read the notation. Files remain in RAM only until power off.
- The Windows launcher prefers native QEMU with GTK, verifies the image checksum and falls back to WSLg.
- The live system remains 179 MiB. It uses Alpine 3.23 packages, Linux 6.18.68, Xorg, Openbox and tint2.

The game uses a shared board. There is no computer opponent or network play. The game exports PGN and does not import it. The live desktop has no installer, persistence, Wi-Fi manager, audio setup or 3D acceleration. Secure Boot is unsupported. Physical USB media and Intel hardware remain untested.

[Gameplay screenshot](https://github.com/Axz-o/szachlinux/blob/v0.2.0/tests/0.2.0/chess.png) · [Test results](https://github.com/Axz-o/szachlinux/blob/v0.2.0/tests/RESULTS.md) · [Instrukcja po polsku](https://github.com/Axz-o/szachlinux/blob/v0.2.0/RUFUS-PL.md)
