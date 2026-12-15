"""Regression cases for the offline board. Run with Python 3 and Tk."""
from pathlib import Path
from datetime import datetime
import hashlib, sys, tarfile, tempfile, unittest
base=Path(__file__).resolve().parents[1]
src=base/'vendor/chess-1.11.2.tar.gz'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='a8b43e5678fdb3000695bdaa573117ad683761e5ca38e591c4826eba6d25bb39'
with tempfile.TemporaryDirectory() as tmp:
    with tarfile.open(src) as f:
        (Path(tmp)/'chess.py').write_bytes(f.extractfile('chess-1.11.2/chess/__init__.py').read())
    sys.path[:0]=[tmp,str(base/'src/root/usr/share/szach')]
    import chess, gambit

class Games(unittest.TestCase):
    def play(self,line):
        b=chess.Board()
        for san in line.split():
            b.push_san(san)
        self.assertEqual(' '.join(gambit.notation(b)),line)
        return b

    def test_checkmate(self):
        b=self.play('f3 e5 g4 Qh4#')
        self.assertTrue(b.is_checkmate())
        pgn=gambit.export_pgn(b,datetime(2026,12,15))
        self.assertIn('[Result "0-1"]',pgn)
        self.assertTrue(pgn.endswith('1. f3 e5 2. g4 Qh4# 0-1\n'))
        b.pop()
        self.assertFalse(b.is_game_over())

    def test_special_moves(self):
        self.play('e4 e5 Nf3 Nc6 Bc4 Bc5 O-O')
        self.play('e4 a6 e5 d5 exd6')
        self.play('a4 h5 a5 h4 a6 h3 axb7 hxg2 bxa8=N')

    def test_coordinates(self):
        app=gambit.ChessWindow.__new__(gambit.ChessWindow)
        for flip in (False,True):
            app.flipped=flip
            self.assertEqual(app.square(0,0),chess.H1 if flip else chess.A8)
            self.assertEqual(len({app.square(x,y) for x in range(8) for y in range(8)}),64)

if __name__=='__main__':
    unittest.main()
