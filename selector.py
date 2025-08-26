import tkinter as tk
from tkinter import ttk, messagebox
from gui import MemoryGameGUI

BG_COLOR = "#f8fafc"
TITLE_COLOR = "#6d8dad"
BUTTON_COLOR = "#f7b7a3"
BUTTON_TEXT = "#444"
BUTTON_ACTIVE = "#f9dcc4"

# Centralización de límites y valores por defecto
MIN_SIZE = 2
MAX_SIZE = 10
DEFAULT_SIZE = 4
BOARD_LABEL_TEMPLATE = "Tablero: {rows} filas x {cols} columnas"
ERROR_MSG = "Selecciona valores válidos (mínimo 2x2, máximo 10x10, cantidad par de cartas)."
START_BUTTON_TEXT = "Iniciar Juego"
FONT_FAMILY = "Segoe UI"
FONT_SIZE_LABEL = 14
FONT_SIZE_BOARD = 12
BUTTON_PADY = 20
COMBO_WIDTH = 5
PAD_X = 10
PAD_Y = 10

def show_size_selector():
    def update_board_label(*args):
        try:
            rows = int(row_var.get())
            cols = int(col_var.get())
            board_label.config(text=BOARD_LABEL_TEMPLATE.format(rows=rows, cols=cols))
        except Exception:
            board_label.config(text="Selecciona filas y columnas")

    def update_col_options(*args):
        try:
            rows = int(row_var.get())
        except Exception:
            rows = DEFAULT_SIZE
        valid_cols = [str(c) for c in range(MIN_SIZE, MAX_SIZE + 1) if (rows * c) % 2 == 0]
        current_col = col_var.get()
        col_combo['values'] = valid_cols
        if current_col not in valid_cols:
            col_var.set(valid_cols[0])

    def update_row_options(*args):
        try:
            cols = int(col_var.get())
        except Exception:
            cols = DEFAULT_SIZE
        valid_rows = [str(r) for r in range(MIN_SIZE, MAX_SIZE + 1) if (r * cols) % 2 == 0]
        current_row = row_var.get()
        row_combo['values'] = valid_rows
        if current_row not in valid_rows:
            row_var.set(valid_rows[0])

    def start_game():
        try:
            rows = int(row_var.get())
            cols = int(col_var.get())
            if rows < MIN_SIZE or cols < MIN_SIZE or rows > MAX_SIZE or cols > MAX_SIZE or (rows * cols) % 2 != 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", ERROR_MSG)
            return
        selector.destroy()
        root = tk.Tk()
        MemoryGameGUI(root, rows, cols)
        root.mainloop()

    selector = tk.Tk()
    selector.title("Selecciona el tamaño del tablero")
    selector.configure(bg=BG_COLOR)
    tk.Label(selector, text="Filas:", font=(FONT_FAMILY, FONT_SIZE_LABEL), bg=BG_COLOR, fg=TITLE_COLOR).grid(row=0, column=0, padx=PAD_X, pady=PAD_Y)
    tk.Label(selector, text="Columnas:", font=(FONT_FAMILY, FONT_SIZE_LABEL), bg=BG_COLOR, fg=TITLE_COLOR).grid(row=1, column=0, padx=PAD_X, pady=PAD_Y)
    row_var = tk.StringVar(value=str(DEFAULT_SIZE))
    col_var = tk.StringVar(value=str(DEFAULT_SIZE))
    row_combo = ttk.Combobox(selector, textvariable=row_var, font=(FONT_FAMILY, FONT_SIZE_LABEL), width=COMBO_WIDTH, state="readonly")
    col_combo = ttk.Combobox(selector, textvariable=col_var, font=(FONT_FAMILY, FONT_SIZE_LABEL), width=COMBO_WIDTH, state="readonly")
    # Inicializar valores válidos
    row_combo['values'] = [str(r) for r in range(MIN_SIZE, MAX_SIZE + 1) if (r * DEFAULT_SIZE) % 2 == 0]
    col_combo['values'] = [str(c) for c in range(MIN_SIZE, MAX_SIZE + 1) if (DEFAULT_SIZE * c) % 2 == 0]
    row_combo.grid(row=0, column=1, padx=PAD_X, pady=PAD_Y)
    col_combo.grid(row=1, column=1, padx=PAD_X, pady=PAD_Y)
    board_label = tk.Label(selector, text=BOARD_LABEL_TEMPLATE.format(rows=DEFAULT_SIZE, cols=DEFAULT_SIZE), font=(FONT_FAMILY, FONT_SIZE_BOARD), bg=BG_COLOR, fg=TITLE_COLOR)
    board_label.grid(row=2, column=0, columnspan=2, pady=(0, PAD_Y))
    row_var.trace_add('write', update_board_label)
    col_var.trace_add('write', update_board_label)
    row_var.trace_add('write', update_col_options)
    col_var.trace_add('write', update_row_options)
    tk.Button(selector, text=START_BUTTON_TEXT, font=(FONT_FAMILY, FONT_SIZE_LABEL), command=start_game, bg=BUTTON_COLOR, fg=BUTTON_TEXT, activebackground=BUTTON_ACTIVE, activeforeground=BUTTON_TEXT, relief="flat", bd=0, cursor="hand2").grid(row=3, column=0, columnspan=2, pady=BUTTON_PADY)
    selector.mainloop()

if __name__ == "__main__":
    show_size_selector() 