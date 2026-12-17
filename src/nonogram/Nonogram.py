
# interface
import tkinter as tk
import customtkinter as ctk

# numerical
import time

from hints import convert_to_labels, format_labels
from builder import prompt_solution
from compare import is_solved

ctk.set_appearance_mode("dark")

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


# template to create a grid of Boxes
class Set():
    def __init__(self, parent, scale, solution):
        
        # attributes
        # define a set
        self.grid = parent
        self.set_list = []
        self.solution = solution
        
        # scale property
        self.scale = scale
        # call place set method to display
        self.place_set()
    
    # creates the set to reflect input scale
    def place_set(self):
        for r in range(self.scale):
            contents = []
            for c in range(self.scale):
                box = Box(self.grid, 60, 60, r, c)
                contents.append(box)
            self.set_list.append(contents)

    # returns a list of set objects and solution
    def output_set_info(self):
        return {'List': self.set_list, 'Solution': self.solution}

    # a function to convert a set object to a matrix of bits (bitmap)
    def convert_to_bitmap(self):
        bits = []
        for box_list in self.set_list:
            local_bits = []
            for box in box_list:
                local_bits.append(int(box.is_flipped))
            bits.append(local_bits)
        return bits


# template to create all labels for a corresponding set
class Labels():
    def __init__(self, label_parent, set_solution):

        # attributes
        self.grid = label_parent
        #
        self.row_reference = convert_to_labels(set_solution)
        self.column_reference = convert_to_labels(list(zip(*set_solution)))
        #
        self.scale = len(set_solution[0])
        #
        self.place_labels()

    # create a range of labels to go beside each row and column
    def place_labels(self):
        for r in range(self.scale):
            label = Label(self.grid, 60, 60, r, self.scale)
            label.configure(text = format_labels(self.row_reference[r], '   '))
        for c in range(self.scale):
            label = Label(self.grid, 60, 60, self.scale, c)
            label.configure(text = format_labels(self.column_reference[c], '\n'))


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

window = Window(600, 600)
start_grid = Grid(window, 250, 250, 2, 85, 85, '#212121')
start_grid.grid_propagate(False)

scale = Toggle(110, 50, start_grid, ['2 x 2', '3 x 3'], '#2D2D2D', '#2F498C', '#323232',
                '#383838', '#2A427F', 0, 0)
start = Select(165, 60, start_grid, 'S  T  A  R  T', 12, '#2D4A93', '#4D6091', 1, 0, start_solve)
options = Select(165, 60, start_grid, 'O  P  T  I  O  N  S', 12, '#2D4A93', '#4D6091', 2, 0)

# event loop
window.mainloop()