
# interface
import tkinter as tk
import customtkinter as ctk

# numerical
import time

from hints import convert_to_labels, format_labels
from builder import prompt_solution
from compare import is_solved

ctk.set_appearance_mode("dark")

# a procedure to present the solve results, including time
def results_panel():
    solve = time.perf_counter() - start_time
    _grid.destroy()

    panel = Grid(window, 225, 225, 2, 0, 0, '#212121')
    panel.grid_propagate(False)

    score = Label(panel, 25, 25, 0, 0)
    score.configure(text = f'{round(solve, 2)}', padx = 60, pady = 60)
