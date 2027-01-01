
# libraries
# _ interface
import tkinter as tk
import customtkinter as ctk
# __ components
from interface.widgets import Select, Toggle, Frame, Submit, Label
from interface.grid import Set, Labels
# _ solution
from logic.compare import is_solved
from logic.builder import prompt_solution


#
class StartPage(Frame):
    def __init__(self, parent, link):
        self.parent = parent
        self.link = link
        # display geometry
        self.width = 250
        self.height = 400
        # edge borders
        self.radius = 2
        # positioning
        self.x = 85
        self.y = 85
        # colour properties
        self.bc = '#212121'

        super().__init__(self.parent, self.width, 
            self.height, self.radius, self.x, 
            self.y, self.bc)

        ctk.set_appearance_mode('dark')
        self.scale = Toggle(110, 50, self, ['2 x 2', '3 x 3', '4 x 4', '5 x 5'], '#2D2D2D', 
                        '#2F498C', '#323232', '#383838', '#2A427F', 0, 0)
        self.start = Select(165, 60, self, 'S T A R T', 12, 
                        '#2D4A93', '#4D6091', 1, 0, self.toggle_pass)
        self.start.grid(pady = 3)
        self.options = Select(165, 60, self, 'O  P  T  I  O  N  S', 12, 
                        '#2D4A93', '#4D6091', 2, 0)
        self.options.grid(pady = (3, 40))

    def toggle_pass(self):
        self.scale.set_state()
        set_pass = int(self.scale.get().split()[0])
        self.link.start_solve(set_pass)

#
class SolvePage(Frame):
    def __init__(self, parent, link, scale):
        self.parent = parent
        self.link = link
        self.scale = scale
        # display geometry
        self.width = 250
        self.height = 250
        # edge borders
        self.radius = 2
        # positioning
        self.x = 0
        self.y = 0
        # colour properties
        self.bc = '#212121'

        super().__init__(self.parent, self.width, self.height, 
            self.radius, self.x, self.y, self.bc)

        self.grid = Frame(self, 1025, 1025, 2, 0, 0, '#2D2D2D')
        self.solution = prompt_solution(self.scale)

        self.set = Set(self.grid, self.scale, self.solution)
        self.labels = Labels(self.grid, self.solution)
        self.submit = Submit(self, '', self.set_check, 0, 1)

    def set_check(self):
        if is_solved(self.set.convert_to_bitmap(), self.solution):
            self.link.show_results()
        else:
            print('-')

#
class ResultsPage(Frame):
    def __init__(self, parent, link, time):
        self.parent = parent
        self.link = link
        self.text = time
        # display geometry
        self.width = 225
        self.height = 225
        # edge borders
        self.radius = 2
        # positioning
        self.x = 0
        self.y = 0
        # colour properties
        self.bc = '#212121'

        super().__init__(self.parent, self.width, self.height,
            self.radius, self.x, self.y, self.bc)
        
        self.score = Label(self, 25, 25, 0, 0)
        self.score.configure(text = f'{round(self.text, 2)}', 
            padx = 60, pady = 60)

