
import time

import tkinter as tk
import customtkinter as ctk

from display import StartPage, SolvePage
from builder import prompt_solution

# template to create a ctk window
class Window(ctk.CTk, tk.Tk):
    def __init__(self, width, height):
        super().__init__()

        # scale attributes
        self.geo_width = width
        self.geo_height = height

        self.geometry(f"{self.geo_width}x{self.geo_height}")

        # switch / set icon
        self.set_icon(tk.PhotoImage(file = "/home/crane/Pictures/Google Icons/BoxIcon.png"))
        self.title("Nonogram")

    def set_icon(self, icon_path):
        self.wm_iconphoto(False, icon_path)

#
class Link():
    def __init__(self):
        self.window = Window(600, 600)
        self.display = None

        self.set = None
        self.solution = None

        self.start_time = None
        self.end_time = None
    
    def set_page(self):
        start_page = StartPage(self.window, self)
        start_page.grid_propagate(False)
        self.display = start_page

        self.window.mainloop()

    def start_solve(self, scale):
        self.start_time = time.perf_counter()
        self.display.destroy()

        solve_page = SolvePage(self.window, self, scale)
        solve_page.grid_propagate(True)
        self.display = solve_page


