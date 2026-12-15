# SPDX-License-Identifier: GPL-3.0-or-later
"""Two-player board for the SzachLinux desktop."""
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import messagebox
import textwrap

import chess

BG, PANEL, INK = '#191a1f', '#25272e', '#15171d'
GOLD, ICE, WHITE, MUTED = '#f4d36a', '#a5dce5', '#f4f2eb', '#abb2be'
LIGHT, DARK = '#d5ddd9', '#668795'


def notation(board):
    replay = board.root()
    moves = []
    for move in board.move_stack:
        moves.append(replay.san(move))
        replay.push(move)
    return moves


def export_pgn(board, when):
    result = board.result()
    tags = [('Event', 'SzachLinux Gambit'), ('Site', 'Local'),
            ('Date', when.strftime('%Y.%m.%d')), ('Round', '1'),
            ('White', 'White'), ('Black', 'Black'), ('Result', result)]
    header = '\n'.join(f'[{key} "{value}"]' for key, value in tags)
    moves = notation(board)
    lines = [f'{i//2+1}. ' + ' '.join(moves[i:i+2]) for i in range(0, len(moves), 2)]
    return header + '\n\n' + textwrap.fill(' '.join(lines + [result]), 76) + '\n'


class ChessWindow:
    def __init__(self, root, logo):
        self.root = root
        self.board = chess.Board()
        self.flipped = False
        self.selected = None
        self.saved = ()
        self.cell = min(70, (root.winfo_screenheight()-160)//8,
                        (root.winfo_screenwidth()-305)//8)
        size = self.cell * 8
        self.canvas = tk.Canvas(root, width=size+22, height=size+22,
                                bg=BG, highlightthickness=0, cursor='hand2')
        self.canvas.pack(side='left')
        self.canvas.bind('<Button-1>', self.click)
        self.canvas.bind('<Button-3>', self.cancel)
        side = tk.Frame(root, bg=BG, width=216, height=size)
        side.pack(side='left', padx=(20, 0), anchor='n')
        side.pack_propagate(False)

        def label(title, font, color, **kwargs):
            item = tk.Label(side, text=title, fg=color, bg=BG, anchor='w',
                            font=font, **kwargs)
            item.pack(fill='x', pady=(0, 5))
            return item

        label('  Gambit', ('Inter', 18, 'bold'), GOLD, image=logo, compound='left')
        self.turn = label('', ('Inter', 13, 'bold'), WHITE)
        self.message = label('', ('Inter', 10), ICE)
        controls = tk.Frame(side, bg=BG)
        controls.pack(side='bottom', fill='x')
        for n, (title, action) in enumerate([('Undo', self.undo), ('Flip', self.flip),
                                               ('Save PGN', self.save), ('New game', self.new)]):
            accent = n == 3
            b = tk.Button(controls, text=title, command=action, relief='flat',
                          cursor='hand2', font=('Inter', 10, 'bold'), pady=7,
                          bg=GOLD if accent else PANEL, fg=INK if accent else WHITE,
                          activebackground=ICE, activeforeground=INK)
            b.grid(row=n//2, column=n%2, pady=(6, 0), padx=(0, 6) if n%2==0 else 0,
                   sticky='ew')
            controls.columnconfigure(n%2, weight=1, uniform='pair')
        self.record = tk.Listbox(side, bg=PANEL, fg=WHITE, selectbackground=PANEL,
                                 selectforeground=WHITE, activestyle='none', height=1,
                                 font=('JetBrains Mono', 11), highlightthickness=0)
        self.record.pack(fill='both', expand=True, pady=(5, 6))
        self.record.bind('<Button-4>', lambda e: self.record.yview_scroll(-2, 'units'))
        self.record.bind('<Button-5>', lambda e: self.record.yview_scroll(2, 'units'))
        for key, fn in [('<Control-z>',self.undo),('<Control-s>',self.save),
                        ('<Control-n>',self.new),('f',self.flip),('<Escape>',self.cancel)]:
            root.bind(key, lambda e, action=fn: action())
        root.protocol('WM_DELETE_WINDOW', self.close)
        self.render()

    def square(self, col, row):
        return chess.square(7-col if self.flipped else col, row if self.flipped else 7-row)

    def render(self):
        c, s, b = self.canvas, self.cell, self.board
        c.delete('all')
        last = b.peek() if b.move_stack else None
        check = b.king(b.turn) if b.is_check() else None
        targets = {m.to_square for m in b.legal_moves if m.from_square == self.selected}
        for row in range(8):
            for col in range(8):
                sq = self.square(col, row)
                x, y = 22+col*s, row*s
                cx, cy = x+s//2, y+s//2
                color = DARK if (row+col)%2 else LIGHT
                if last and sq in (last.from_square,last.to_square):
                    color = '#b7ad63' if (row+col)%2 else '#f7e39c'
                if sq == self.selected:
                    color = GOLD
                if sq == check:
                    color = '#ec8273'
                c.create_rectangle(x, y, x+s, y+s, fill=color, outline='')
                if not col:
                    c.create_text(8,cy,text=chess.square_name(sq)[1],fill=MUTED,font=('JetBrains Mono',10))
                if row == 7:
                    c.create_text(cx,y+s+12,text=chess.square_name(sq)[0],fill=MUTED,font=('JetBrains Mono',10))
                piece = b.piece_at(sq)
                if piece:
                    glyph = chess.Piece(piece.piece_type, chess.BLACK).unicode_symbol()
                    font = ('DejaVu Sans', -int(s*.82))
                    if piece.color:
                        for dx,dy in ((-1,0),(1,0),(0,-1),(0,2)):
                            c.create_text(cx+dx,cy+dy,text=glyph,font=font,fill=INK)
                    c.create_text(cx,cy,text=glyph,font=font,fill='#fffdf3' if piece.color else INK)
                if sq in targets:
                    if piece:
                        c.create_oval(x+3,y+3,x+s-3,y+s-3,width=3,outline='#b65d36')
                    else:
                        r = s//8
                        c.create_oval(cx-r,cy-r,cx+r,cy+r,fill='#32545a',outline='')
        outcome = b.outcome()
        if outcome:
            status = 'Draw' if outcome.winner is None else ('White wins' if outcome.winner else 'Black wins')
            detail = outcome.termination.name.replace('_',' ').capitalize()
        else:
            status = 'White to move' if b.turn else 'Black to move'
            detail = 'Check' if check is not None else 'Local   /   Two players'
        self.turn.config(text=status)
        self.message.config(text=detail)
        moves = notation(b)
        self.record.delete(0, 'end')
        self.record.insert('end', '   #   White   Black')
        self.record.itemconfig(0,fg=MUTED)
        for i in range(0, len(moves), 2):
            other = moves[i+1] if i+1<len(moves) else ''
            self.record.insert('end', f' {i//2+1:3}   {moves[i]:8}{other}')
        if moves:
            self.record.itemconfig('end',fg=GOLD)
            self.record.see('end')

    def click(self, event):
        col, row = (event.x-22)//self.cell, event.y//self.cell
        if not (0 <= col < 8 and 0 <= row < 8) or self.board.is_game_over():
            return
        dest = self.square(col,row)
        if self.selected == dest:
            self.cancel()
            return
        if self.board.color_at(dest) == self.board.turn:
            self.selected = dest
            self.render()
            return
        choices = [m for m in self.board.legal_moves
                   if m.from_square == self.selected and m.to_square == dest]
        if len(choices)==1:
            self.play(choices[0])
        elif choices:
            pop = tk.Toplevel(self.root)
            pop.title('Promote pawn')
            pop.transient(self.root)
            def promote(move):
                pop.destroy()
                self.play(move)
            for m in choices:
                tk.Button(pop, text=chess.piece_name(m.promotion).title(), bg=PANEL,
                          fg=GOLD, padx=14, pady=12, command=lambda move=m:promote(move)).pack(side='left')
            pop.wait_visibility()
            if pop.winfo_exists():
                pop.grab_set()
        else:
            self.cancel()

    def play(self, move):
        self.board.push(move)
        self.cancel()

    def cancel(self, event=None):
        self.selected = None
        self.render()

    def undo(self):
        if self.board.move_stack:
            self.board.pop()
        self.cancel()

    def flip(self):
        self.flipped = not self.flipped
        self.render()

    def save(self):
        now = datetime.now()
        folder = Path.home()/'Documents'
        try:
            path = folder / now.strftime('Gambit-%Y%m%d-%H%M%S-%f.pgn')
            with path.open('x',encoding='utf-8') as stream:
                stream.write(export_pgn(self.board,now))
        except OSError as err:
            messagebox.showerror('Save PGN',str(err))
            return
        self.saved = tuple(self.board.move_stack)
        self.message.config(text='Saved in Documents (RAM)')

    def confirm(self):
        if not self.board.move_stack or tuple(self.board.move_stack)==self.saved:
            return True
        return messagebox.askyesno('Gambit','Discard the unsaved game?')

    def new(self):
        if self.confirm():
            self.board.reset()
            self.saved = ()
            self.flipped = False
            self.cancel()

    def close(self):
        if self.confirm():
            self.root.destroy()
