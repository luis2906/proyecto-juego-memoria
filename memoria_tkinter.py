import tkinter as tk
from tkinter import messagebox, ttk
import random

# Paleta de colores pasteles
BG_COLOR = "#f8fafc"           # Fondo general
CARD_BACK_COLOR = "#a3c9e2"    # Azul pastel
CARD_FRONT_COLOR = "#fff1e6"   # Crema pastel
MATCH_COLOR = "#b6e2d3"        # Verde pastel
TITLE_COLOR = "#6d8dad"        # Azul grisáceo
TEXT_COLOR = "#444"
BUTTON_COLOR = "#f7b7a3"       # Coral pastel
BUTTON_TEXT = "#444"
BUTTON_ACTIVE = "#f9dcc4"      # Amarillo pastel
RESET_COLOR = "#b5aedc"        # Lila pastel
RESET_ACTIVE = "#d6c8f5"
NEWGAME_COLOR = "#f7b7a3"
NEWGAME_ACTIVE = "#f9dcc4"

class MemoryGame:
    def __init__(self, root, rows, cols):
        self.root = root
        self.rows = rows
        self.cols = cols
        self.root.title("Juego de Memoria Visual")
        self.root.configure(bg=BG_COLOR)
        self.frame = tk.Frame(self.root, bg=BG_COLOR, padx=20, pady=20)
        self.frame.pack(expand=True, fill="both")
        self.cards = []
        self.flipped = []
        self.matched = set()
        self.tries = 0
        self.locked = False
        self.create_widgets()
        self.reset_game()

    def get_card_size(self):
        base = 8
        width = max(3, int(base * (6 / self.cols)))
        height = max(2, int(base * (4 / self.rows)))
        font_size = max(10, int(28 * (6 / max(self.rows, self.cols))))
        return width, height, ("Segoe UI", font_size, "bold")

    def create_widgets(self):
        title = tk.Label(self.frame, text="Juego de Memoria", font=("Segoe UI", 28, "bold"), bg=BG_COLOR, fg=TITLE_COLOR)
        title.grid(row=0, column=0, columnspan=self.cols, pady=(0, 20))
        self.buttons = []
        width, height, card_font = self.get_card_size()
        for r in range(self.rows):
            row = []
            for c in range(self.cols):
                btn = tk.Button(
                    self.frame, text="?", width=width, height=height,
                    font=card_font, bg=CARD_BACK_COLOR, fg=TEXT_COLOR,
                    command=lambda row=r, col=c: self.on_card_click(row, col),
                    relief="flat", bd=0, activebackground=BUTTON_ACTIVE, activeforeground=TEXT_COLOR,
                    highlightthickness=0, cursor="hand2"
                )
                btn.grid(row=r+1, column=c, padx=6, pady=6, sticky="nsew")
                btn.configure(overrelief="ridge")
                self.frame.grid_rowconfigure(r+1, weight=1)
                self.frame.grid_columnconfigure(c, weight=1)
                row.append(btn)
            self.buttons.append(row)
        self.counter_label = tk.Label(self.frame, text="Intentos: 0", font=("Segoe UI", 16), bg=BG_COLOR, fg=TEXT_COLOR)
        self.counter_label.grid(row=self.rows+1, column=0, columnspan=self.cols, pady=(20, 0))
        self.reset_btn = tk.Button(self.frame, text="Reiniciar", font=("Segoe UI", 14), command=self.reset_game, bg=RESET_COLOR, fg=BUTTON_TEXT, activebackground=RESET_ACTIVE, activeforeground=BUTTON_TEXT, relief="flat", bd=0, cursor="hand2")
        self.reset_btn.grid(row=self.rows+2, column=0, columnspan=self.cols, pady=(10, 0))

    def reset_game(self):
        total_cards = self.rows * self.cols
        if total_cards % 2 != 0:
            messagebox.showerror("Error", "El número de cartas debe ser par.")
            self.root.destroy()
            return
        values = list(range(1, (total_cards)//2 + 1)) * 2
        random.shuffle(values)
        self.cards = [values[i*self.cols:(i+1)*self.cols] for i in range(self.rows)]
        self.flipped = []
        self.matched = set()
        self.tries = 0
        self.locked = False
        self.counter_label.config(text="Intentos: 0")
        width, height, card_font = self.get_card_size()
        for r in range(self.rows):
            for c in range(self.cols):
                btn = self.buttons[r][c]
                btn.config(text="?", state="normal", bg=CARD_BACK_COLOR, fg=TEXT_COLOR, relief="flat", width=width, height=height, font=card_font)

    def on_card_click(self, row, col):
        if self.locked:
            return
        if (row, col) in self.matched or (row, col) in self.flipped:
            return
        btn = self.buttons[row][col]
        btn.config(text=str(self.cards[row][col]), bg=CARD_FRONT_COLOR, fg=TEXT_COLOR, relief="flat")
        self.flipped.append((row, col))
        if len(self.flipped) == 2:
            self.locked = True
            self.root.after(600, self.check_match)

    def check_match(self):
        (r1, c1), (r2, c2) = self.flipped
        v1 = self.cards[r1][c1]
        v2 = self.cards[r2][c2]
        if v1 == v2:
            self.matched.add((r1, c1))
            self.matched.add((r2, c2))
            self.buttons[r1][c1].config(text=str(v1), bg=MATCH_COLOR, fg=TEXT_COLOR, relief="flat", state="disabled")
            self.buttons[r2][c2].config(text=str(v2), bg=MATCH_COLOR, fg=TEXT_COLOR, relief="flat", state="disabled")
            self.locked = False
        else:
            self.root.after(500, lambda: self.hide_cards_and_unlock((r1, c1), (r2, c2)))
        self.tries += 1
        self.counter_label.config(text=f"Intentos: {self.tries}")
        self.flipped = []
        if len(self.matched) == self.rows * self.cols:
            self.root.after(500, self.show_win)

    def hide_cards(self, pos1, pos2):
        for (r, c) in [pos1, pos2]:
            btn = self.buttons[r][c]
            btn.config(text="?", bg=CARD_BACK_COLOR, fg=TEXT_COLOR, relief="flat")

    def hide_cards_and_unlock(self, pos1, pos2):
        self.hide_cards(pos1, pos2)
        self.locked = False

    def show_win(self):
        messagebox.showinfo("¡Felicidades!", f"¡Has ganado en {self.tries} intentos!")
        self.reset_game()

# --- Selector de tamaño con diseño pastel ---
def show_size_selector():
    def update_board_label(*args):
        try:
            rows = int(row_var.get())
            cols = int(col_var.get())
            board_label.config(text=f"Tablero: {rows} filas x {cols} columnas")
        except Exception:
            board_label.config(text="Selecciona filas y columnas")

    def start_game():
        try:
            rows = int(row_var.get())
            cols = int(col_var.get())
            if rows < 2 or cols < 2 or rows > 10 or cols > 10 or (rows * cols) % 2 != 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Selecciona valores válidos (mínimo 2x2, máximo 10x10, cantidad par de cartas).")
            return
        selector.destroy()
        launch_main_game(rows, cols)

    def launch_main_game(rows, cols):
        root = tk.Tk()
        app = MemoryGameWithRestart(root, rows, cols)
        root.mainloop()

    selector = tk.Tk()
    selector.title("Selecciona el tamaño del tablero")
    selector.configure(bg=BG_COLOR)
    tk.Label(selector, text="Filas:", font=("Segoe UI", 14), bg=BG_COLOR, fg=TITLE_COLOR).grid(row=0, column=0, padx=10, pady=10)
    tk.Label(selector, text="Columnas:", font=("Segoe UI", 14), bg=BG_COLOR, fg=TITLE_COLOR).grid(row=1, column=0, padx=10, pady=10)
    row_var = tk.StringVar(value="4")
    col_var = tk.StringVar(value="4")
    row_combo = ttk.Combobox(selector, textvariable=row_var, font=("Segoe UI", 14), width=5, state="readonly")
    col_combo = ttk.Combobox(selector, textvariable=col_var, font=("Segoe UI", 14), width=5, state="readonly")
    row_combo['values'] = tuple(str(i) for i in range(2, 11))
    col_combo['values'] = tuple(str(i) for i in range(2, 11))
    row_combo.grid(row=0, column=1, padx=10, pady=10)
    col_combo.grid(row=1, column=1, padx=10, pady=10)
    board_label = tk.Label(selector, text="Tablero: 4 filas x 4 columnas", font=("Segoe UI", 12), bg=BG_COLOR, fg=TITLE_COLOR)
    board_label.grid(row=2, column=0, columnspan=2, pady=(0, 10))
    row_var.trace_add('write', update_board_label)
    col_var.trace_add('write', update_board_label)
    tk.Button(selector, text="Iniciar Juego", font=("Segoe UI", 14), command=start_game, bg=BUTTON_COLOR, fg=BUTTON_TEXT, activebackground=BUTTON_ACTIVE, activeforeground=BUTTON_TEXT, relief="flat", bd=0, cursor="hand2").grid(row=3, column=0, columnspan=2, pady=20)
    selector.mainloop()

class MemoryGameWithRestart(MemoryGame):
    def __init__(self, root, rows, cols):
        super().__init__(root, rows, cols)
        self.add_new_game_button()

    def add_new_game_button(self):
        self.new_game_btn = tk.Button(self.frame, text="Nuevo Juego", font=("Segoe UI", 14), command=self.restart_to_selector, bg=NEWGAME_COLOR, fg=BUTTON_TEXT, activebackground=NEWGAME_ACTIVE, activeforeground=BUTTON_TEXT, relief="flat", bd=0, cursor="hand2")
        self.new_game_btn.grid(row=self.rows+3, column=0, columnspan=self.cols, pady=(10, 0))

    def restart_to_selector(self):
        self.root.destroy()
        show_size_selector()

if __name__ == "__main__":
    show_size_selector() 