import tkinter as tk
from tkinter import messagebox
from logic import MemoryGameLogic
from strategy import SimpleMatchStrategy

# --- Constantes de configuración visual y textos ---
BG_COLOR = "#f8fafc"
CARD_BACK_COLOR = "#a3c9e2"
CARD_FRONT_COLOR = "#fff1e6"
MATCH_COLOR = "#b6e2d3"
TITLE_COLOR = "#6d8dad"
TEXT_COLOR = "#444"
BUTTON_COLOR = "#f7b7a3"
BUTTON_TEXT = "#444"
BUTTON_ACTIVE = "#f9dcc4"
RESET_COLOR = "#b5aedc"
RESET_ACTIVE = "#d6c8f5"
NEWGAME_COLOR = "#f7b7a3"
NEWGAME_ACTIVE = "#f9dcc4"

# --- Constantes de textos ---
TITLE_TEXT = "Juego de Memoria"
WINDOW_TITLE = "Juego de Memoria Visual"
ATTEMPTS_TEXT = "Intentos: {}"
RESET_TEXT = "Reiniciar"
NEW_GAME_TEXT = "Nuevo Juego"
WIN_MESSAGE = "¡Felicidades!"
WIN_DETAIL = "¡Has ganado en {} intentos!"
CARD_BACK_TEXT = "?"

# --- Constantes de layout y fuentes ---
BASE_SIZE = 8
PAD_X = 6
PAD_Y = 6
TITLE_FONT_SIZE = 28
BUTTON_FONT_SIZE = 14
COUNTER_FONT_SIZE = 16
CARD_FONT_NAME = "Segoe UI"
CARD_FONT_WEIGHT = "bold"

class MemoryGameGUI:
    best_score_file = "best_score.txt"
    best_score = None
    best_player = None

    def __init__(self, root, rows, cols):
        self.root = root
        self.rows = rows
        self.cols = cols
        self.logic = MemoryGameLogic(rows, cols, SimpleMatchStrategy())
        self.root.title(WINDOW_TITLE)
        self.root.configure(bg=BG_COLOR)
        self.frame = tk.Frame(self.root, bg=BG_COLOR, padx=20, pady=20)
        self.frame.pack(expand=True, fill="both")
        self.locked = False
        self.load_best_score()
        self.create_widgets()
        self.update_board()

    def get_card_size(self):
        width = max(3, int(BASE_SIZE * (6 / self.cols)))
        height = max(2, int(BASE_SIZE * (4 / self.rows)))
        font_size = max(10, int(TITLE_FONT_SIZE * (6 / max(self.rows, self.cols))))
        return width, height, (CARD_FONT_NAME, font_size, CARD_FONT_WEIGHT)

    def create_widgets(self):
        title = tk.Label(self.frame, text=TITLE_TEXT, font=(CARD_FONT_NAME, TITLE_FONT_SIZE, CARD_FONT_WEIGHT), bg=BG_COLOR, fg=TITLE_COLOR)
        title.grid(row=0, column=0, columnspan=self.cols, pady=(0, 20))
        self.best_label = tk.Label(self.frame, text=self.get_best_score_text(), font=(CARD_FONT_NAME, COUNTER_FONT_SIZE), bg=BG_COLOR, fg=TITLE_COLOR)
        self.best_label.grid(row=1, column=0, columnspan=self.cols, pady=(0, 10))
        self.buttons = []
        width, height, card_font = self.get_card_size()
        for r in range(self.rows):
            row = []
            for c in range(self.cols):
                btn = tk.Button(
                    self.frame, text=CARD_BACK_TEXT, width=width, height=height,
                    font=card_font, bg=CARD_BACK_COLOR, fg=TEXT_COLOR,
                    command=lambda row=r, col=c: self.on_card_click(row, col),
                    relief="flat", bd=0, activebackground=BUTTON_ACTIVE, activeforeground=TEXT_COLOR,
                    highlightthickness=0, cursor="hand2"
                )
                btn.grid(row=r+2, column=c, padx=PAD_X, pady=PAD_Y, sticky="nsew")
                btn.configure(overrelief="ridge")
                self.frame.grid_rowconfigure(r+2, weight=1)
                self.frame.grid_columnconfigure(c, weight=1)
                row.append(btn)
            self.buttons.append(row)
        self.counter_label = tk.Label(self.frame, text=ATTEMPTS_TEXT.format(0), font=(CARD_FONT_NAME, COUNTER_FONT_SIZE), bg=BG_COLOR, fg=TEXT_COLOR)
        self.counter_label.grid(row=self.rows+2, column=0, columnspan=self.cols, pady=(20, 0))
        self.reset_btn = tk.Button(self.frame, text=RESET_TEXT, font=(CARD_FONT_NAME, BUTTON_FONT_SIZE), command=self.reset_game, bg=RESET_COLOR, fg=BUTTON_TEXT, activebackground=RESET_ACTIVE, activeforeground=BUTTON_TEXT, relief="flat", bd=0, cursor="hand2")
        self.reset_btn.grid(row=self.rows+3, column=0, columnspan=self.cols, pady=(10, 0))
        self.new_game_btn = tk.Button(self.frame, text=NEW_GAME_TEXT, font=(CARD_FONT_NAME, BUTTON_FONT_SIZE), command=self.restart_to_selector, bg=NEWGAME_COLOR, fg=BUTTON_TEXT, activebackground=NEWGAME_ACTIVE, activeforeground=BUTTON_TEXT, relief="flat", bd=0, cursor="hand2")
        self.new_game_btn.grid(row=self.rows+4, column=0, columnspan=self.cols, pady=(10, 0))

    def update_board(self):
        width, height, card_font = self.get_card_size()
        for r in range(self.rows):
            for c in range(self.cols):
                card = self.logic.cards[r][c]
                btn = self.buttons[r][c]
                if card.matched:
                    btn.config(text=str(card.value), bg=MATCH_COLOR, fg=TEXT_COLOR, relief="flat", state="disabled")
                elif card.flipped:
                    btn.config(text=str(card.value), bg=CARD_FRONT_COLOR, fg=TEXT_COLOR, relief="flat", state="normal")
                else:
                    btn.config(text=CARD_BACK_TEXT, bg=CARD_BACK_COLOR, fg=TEXT_COLOR, relief="flat", state="normal")
        self.counter_label.config(text=ATTEMPTS_TEXT.format(self.logic.tries))

    def on_card_click(self, row, col):
        if self.locked:
            return
        if not self.logic.flip_card(row, col):
            return
        self.update_board()
        if len(self.logic.flipped_cards) == 2:
            self.locked = True
            self.root.after(600, self.check_match)

    def check_match(self):
        self.logic.check_match()
        self.update_board()
        self.locked = False
        if self.logic.is_finished():
            if self.best_score is None or self.logic.tries < self.best_score:
                player = self.ask_player_name()
                if player:
                    self.save_best_score(self.logic.tries, player)
                    self.best_label.config(text=self.get_best_score_text())
                    messagebox.showinfo(WIN_MESSAGE, f"¡Nuevo récord! {player}, ganaste en {self.logic.tries} intentos.")
                else:
                    messagebox.showinfo(WIN_MESSAGE, WIN_DETAIL.format(self.logic.tries))
            else:
                messagebox.showinfo(WIN_MESSAGE, WIN_DETAIL.format(self.logic.tries))
            self.reset_game()

    def reset_game(self):
        self.logic.reset_game()
        self.update_board()
        self.locked = False

    def restart_to_selector(self):
        self.root.destroy()
        from selector import show_size_selector
        show_size_selector()

    def get_best_score_text(self):
        if self.best_score is not None and self.best_player is not None:
            return f"Mejor score: {self.best_score} intentos por {self.best_player}"
        else:
            return "Mejor score: --"

    def load_best_score(self):
        try:
            with open(self.best_score_file, "r", encoding="utf-8") as f:
                line = f.read().strip()
                if line:
                    parts = line.split(",")
                    self.best_score = int(parts[0])
                    self.best_player = parts[1]
        except Exception:
            self.best_score = None
            self.best_player = None

    def save_best_score(self, score, player):
        with open(self.best_score_file, "w", encoding="utf-8") as f:
            f.write(f"{score},{player}")
        self.best_score = score
        self.best_player = player

    def ask_player_name(self):
        name = tk.simpledialog.askstring("Nombre del jugador", "¡Nuevo récord! Ingresa tu nombre:")
        if name:
            return name.strip()
        return None 