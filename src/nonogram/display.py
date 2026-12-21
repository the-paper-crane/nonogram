
import tkinter as tk
import customtkinter as ctk

from widgets import Frame, Select, Toggle
from compare import is_solved

#
class StartPage(Frame):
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

        self.scale = Toggle(110, 50, self, ['2 x 2', '3 x 3'], '#2D2D2D', 
                        '#2F498C', '#323232', '#383838', '#2A427F', 0, 0)
        self.start = Select(110, 50, self, ['2 x 2', '3 x 3'], '#2D2D2D', 
                        '#2F498C', '#323232', '#383838', '#2A427F', 0, 0)
        self.options = Select(165, 60, self, 'O  P  T  I  O  N  S', 12, 
                        '#2D4A93', '#4D6091', 2, 0)

        super().__init__(self.parent, self.width, 
            self.height, self.radius, self.x, 
            self.y, self.bc)


class SolvePage(Frame):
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
