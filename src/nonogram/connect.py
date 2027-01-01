
# libraries
# _ interface
import tkinter as tk
import customtkinter as ctk
# __ pages
from interface.display import StartPage, SolvePage, ResultsPage
# _ time
import time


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

        self.start_time = None
        self.solve_time = None
    
    def set_page(self):
        start_page = StartPage(self.window, self)
        start_page.grid_propagate(False)
        self.display = start_page

        self.window.mainloop()

    def start_solve(self, scale):
        self.start_time = time.perf_counter()
        self.display.destroy()

        self.display = SolvePage(self.window, self, scale)
        self.display.grid_propagate(True)

    def show_results(self):
        self.solve_time = time.perf_counter() - self.start_time
        self.display.destroy()

        self.display = ResultsPage(self.window, self, self.solve_time)
        self.display.grid_propagate(False)

