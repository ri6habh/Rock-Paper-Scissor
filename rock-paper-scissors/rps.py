"""
Rock Paper Scissors — matching the uploaded UI design
Run: python rps.py
"""

import tkinter as tk
import random, time

# ── Palette (matching the lavender/maroon UI) ─────────────────────────────
BG        = "#d8d4e8"   # lavender background
CARD_BG   = "#ffffff"   # white card
CARD_BD   = "#7a1a3a"   # maroon border
TEXT_DARK = "#5a0a2a"   # deep maroon text
BTN_BG    = "#6b1030"   # dark maroon button
BTN_FG    = "#ffffff"
SCORE_BD  = "#7a1a3a"
SCORE_BG  = "#ffffff"
WIN_COL   = "#2a7a2a"
LOSE_COL  = "#7a1a1a"
TIE_COL   = "#444466"

TIMER_START = 10   # seconds to pick

# ── Hand emoji art (large Unicode) ────────────────────────────────────────
ICONS = {
    "Rock":     "✊",
    "Paper":    "✋",
    "Scissors": "✌️",
}

BEATS = {
    "Rock":     "Scissors",
    "Paper":    "Rock",
    "Scissors": "Paper",
}


class RPSGame(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rock Paper Scissors")
        self.configure(bg=BG)
        self.resizable(False, False)

        self.player_score = 0
        self.computer_score = 0
        self._timer_id = None
        self._time_left = TIMER_START
        self._waiting = True   # True = player hasn't chosen yet

        self._build_ui()
        self._start_timer()

    # ── Build UI ──────────────────────────────────────────────────────────
    def _build_ui(self):
        root_pad = tk.Frame(self, bg=BG)
        root_pad.pack(padx=40, pady=30)

        # ── Score row ─────────────────────────────────────────────────────
        score_row = tk.Frame(root_pad, bg=BG)
        score_row.pack(pady=(0, 28))

        self._player_lbl = self._score_pill(score_row, "Player: 0")
        self._player_lbl.pack(side="left", padx=12)

        self._comp_lbl = self._score_pill(score_row, "Computer: 0")
        self._comp_lbl.pack(side="left", padx=12)

        # ── Choice cards ──────────────────────────────────────────────────
        cards_row = tk.Frame(root_pad, bg=BG)
        cards_row.pack(pady=(0, 24))

        self._cards = {}
        for choice in ["Rock", "Paper", "Scissors"]:
            card = self._make_card(cards_row, choice)
            card.pack(side="left", padx=12)
            self._cards[choice] = card

        # ── Result / status label ─────────────────────────────────────────
        self._result_lbl = tk.Label(root_pad,
            text="Choose your weapon!",
            font=("Helvetica", 18, "bold"),
            bg=BG, fg=TEXT_DARK)
        self._result_lbl.pack(pady=(0, 4))

        # ── Timer label ───────────────────────────────────────────────────
        self._timer_lbl = tk.Label(root_pad,
            text=f"Time left: {TIMER_START}s",
            font=("Helvetica", 16),
            bg=BG, fg=TEXT_DARK)
        self._timer_lbl.pack(pady=(0, 24))

        # ── Computer choice display (hidden until reveal) ─────────────────
        self._comp_choice_lbl = tk.Label(root_pad,
            text="",
            font=("Helvetica", 14),
            bg=BG, fg=TEXT_DARK)
        self._comp_choice_lbl.pack(pady=(0, 8))

        # ── Play Again button ─────────────────────────────────────────────
        self._play_btn = tk.Button(root_pad,
            text="Play Again",
            font=("Helvetica", 15, "bold"),
            bg=BTN_BG, fg=BTN_FG,
            activebackground="#4a0820",
            activeforeground=BTN_FG,
            relief="flat", bd=0,
            padx=48, pady=14,
            cursor="hand2",
            command=self._play_again)
        self._play_btn.pack(pady=(0, 4))
        # Rounded look via highlight
        self._play_btn.config(highlightbackground=BTN_BG, highlightthickness=0)

        # Collect all widgets that need BG colour swapped during flash
        self._all_bg_widgets = [
            root_pad, score_row, cards_row,
            self._result_lbl, self._timer_lbl,
            self._comp_choice_lbl,
        ]
        for card in self._cards.values():
            self._all_bg_widgets.append(card)

    # ── Score pill widget ─────────────────────────────────────────────────
    def _score_pill(self, parent, text):
        f = tk.Frame(parent, bg=SCORE_BG,
                     highlightbackground=SCORE_BD,
                     highlightthickness=2)
        lbl = tk.Label(f, text=text,
                       font=("Helvetica", 14, "bold"),
                       bg=SCORE_BG, fg=TEXT_DARK,
                       padx=18, pady=8)
        lbl.pack()
        # Store frame ref on label so we can reconfigure border
        lbl._frame = f
        return lbl

    # ── Card widget ───────────────────────────────────────────────────────
    def _make_card(self, parent, choice):
        outer = tk.Frame(parent, bg=BG)

        f = tk.Frame(outer, bg=CARD_BG,
                     highlightbackground=CARD_BD,
                     highlightthickness=2,
                     width=120, height=120)
        f.pack_propagate(False)
        f.pack()

        icon_lbl = tk.Label(f, text=ICONS[choice],
                            font=("Helvetica", 48),
                            bg=CARD_BG, fg=TEXT_DARK,
                            cursor="hand2")
        icon_lbl.pack(expand=True)

        # Bind click
        for widget in [f, icon_lbl]:
            widget.bind("<Button-1>", lambda e, c=choice: self._player_pick(c))
            widget.bind("<Enter>",    lambda e, fr=f: fr.config(bg="#f0e8f0"))
            widget.bind("<Leave>",    lambda e, fr=f: fr.config(bg=CARD_BG))

        # Store inner frame ref
        outer._inner  = f
        outer._icon   = icon_lbl
        outer._choice = choice
        return outer

    # ── Timer logic ───────────────────────────────────────────────────────
    def _start_timer(self):
        self._time_left = TIMER_START
        self._waiting   = True
        self._timer_lbl.config(text=f"Time left: {self._time_left}s", fg=TEXT_DARK)
        self._tick()

    def _tick(self):
        if not self._waiting:
            return
        self._timer_lbl.config(text=f"Time left: {self._time_left}s")
        if self._time_left <= 3:
            self._timer_lbl.config(fg=LOSE_COL)
        if self._time_left <= 0:
            # Time's up — computer wins this round automatically
            self._waiting = False
            comp = random.choice(["Rock", "Paper", "Scissors"])
            self._resolve(None, comp, timeout=True)
            return
        self._time_left -= 1
        self._timer_id = self.after(1000, self._tick)

    def _stop_timer(self):
        if self._timer_id:
            self.after_cancel(self._timer_id)
            self._timer_id = None

    # ── Game logic ────────────────────────────────────────────────────────
    def _player_pick(self, choice):
        if not self._waiting:
            return
        self._waiting = False
        self._stop_timer()
        comp = random.choice(["Rock", "Paper", "Scissors"])
        self._highlight_card(choice)
        self._resolve(choice, comp)

    def _flash_bg(self, color, steps=6, delay=60):
        """Flash the entire window background, then restore to BG."""
        if steps == 0:
            # Restore all frames to original BG
            self.configure(bg=BG)
            for w in self._all_bg_widgets:
                try: w.config(bg=BG)
                except: pass
            return
        flash_color = color if steps % 2 == 0 else BG
        self.configure(bg=flash_color)
        for w in self._all_bg_widgets:
            try: w.config(bg=flash_color)
            except: pass
        self.after(delay, self._flash_bg, color, steps - 1, delay)

    def _resolve(self, player, comp, timeout=False):
        self._timer_lbl.config(text="", fg=TEXT_DARK)

        if timeout:
            self._result_lbl.config(text="⏱  Time's up! You lose this round.", fg=LOSE_COL)
            self.computer_score += 1
            self._flash_bg("#cc2222")
        elif player == comp:
            self._result_lbl.config(text=f"It's a tie!  {ICONS[player]} vs {ICONS[comp]}", fg=TIE_COL)
            self._flash_bg("#888844")
        elif BEATS[player] == comp:
            self._result_lbl.config(text=f"You win!  {ICONS[player]} beats {ICONS[comp]} 🎉", fg=WIN_COL)
            self.player_score += 1
            self._flash_bg("#22aa44")
        else:
            self._result_lbl.config(text=f"You lose!  {ICONS[comp]} beats {ICONS[player]}", fg=LOSE_COL)
            self.computer_score += 1
            self._flash_bg("#cc2222")

        # Show computer choice
        comp_text = f"Computer chose: {ICONS[comp]}  {comp}"
        self._comp_choice_lbl.config(text=comp_text)

        # Update scores
        self._player_lbl.config(text=f"Player: {self.player_score}")
        self._comp_lbl.config(text=f"Computer: {self.computer_score}")

    def _highlight_card(self, chosen):
        """Highlight the selected card with maroon border."""
        for choice, card in self._cards.items():
            if choice == chosen:
                card._inner.config(highlightbackground="#2a7a2a", highlightthickness=3,
                                   bg="#e8f5e8")
                card._icon.config(bg="#e8f5e8")
            else:
                card._inner.config(highlightbackground="#cccccc", bg="#f5f5f5")
                card._icon.config(bg="#f5f5f5")

    def _play_again(self):
        """Reset for a new round."""
        self._stop_timer()
        self._comp_choice_lbl.config(text="")
        self._result_lbl.config(text="Choose your weapon!", fg=TEXT_DARK)
        self._timer_lbl.config(text=f"Time left: {TIMER_START}s", fg=TEXT_DARK)

        # Reset card styles
        for card in self._cards.values():
            card._inner.config(highlightbackground=CARD_BD, highlightthickness=2, bg=CARD_BG)
            card._icon.config(bg=CARD_BG)

        self._start_timer()


if __name__ == "__main__":
    RPSGame().mainloop()
