
import tkinter as tk
import customtkinter as ctk

from widgets import Frame, Select, Toggle
from compare import is_solved

#
class Start_Page(Frame):
    def __init__(self, parent, link):
        self.parent = parent
        self.link = link
        # display geometry
        self.width = 250
        self.height = 250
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

    def set_widgets(self):
        scale = Toggle(110, 50, self, ['2 x 2', '3 x 3'], '#2D2D2D', '#2F498C', '#323232',
                '#383838', '#2A427F', 0, 0)
        start = Select(165, 60, self, 'S  T  A  R  T', 12, '#2D4A93', '#4D6091', 1, 0, self.link.start_solve)
        options = Select(165, 60, self, 'O  P  T  I  O  N  S', 12, '#2D4A93', '#4D6091', 2, 0)

class Solve_Page(Frame):
    def __init__(self, parent, link):
        self.parent = parent
        self.link = link
        # display geometry
        self.width = 250
        self.height = 250
        # edge borders
        self.radius = 2
        # positioning
        self.x = 85
        self.y = 85
        # colour properties
        self.bc = '#212121'

    def set_check(self):
        if is_solved(self.link.set.convert_to_bitmap(), self.link.solution):
            # results_panel()
            print('+')
        else:
            print('-')
