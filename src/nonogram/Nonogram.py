
# interface
import tkinter as tk
import customtkinter as ctk

# numerical
import time

from hints import convert_to_labels, format_labels
from builder import prompt_solution
from compare import is_solved

ctk.set_appearance_mode("dark")

# a procedure called after start is clicked, create solve grid
def start_solve():
    global _grid
    global start_time

    start_time = time.perf_counter()
    start_grid.destroy()
    scale.set_state()
    set_pass = int(scale.get().split()[0])

    _grid = Grid(window, 425, 425, 2, 85, 85, '#212121')
    _grid.grid_propagate(False)
    solve_grid = Grid(_grid, 1025, 1025, 2, 0, 0, '#2D2D2D')
    solution = prompt_solution(set_pass)

    set1 = Set(solve_grid, set_pass, solution)
    labels = Labels(solve_grid, solution)

    submit_button = Submit(_grid, '', set1, 0, 1)

# a procedure to present the solve results, including time
def results_panel():
    solve = time.perf_counter() - start_time
    _grid.destroy()

    panel = Grid(window, 225, 225, 2, 0, 0, '#212121')
    panel.grid_propagate(False)

    score = Label(panel, 25, 25, 0, 0)
    score.configure(text = f'{round(solve, 2)}', padx = 60, pady = 60)
