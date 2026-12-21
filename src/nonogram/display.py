
import tkinter as tk
import customtkinter as ctk

from widgets import Grid, Select, Toggle

#
class Start_Grid(Grid):
    def __init__(self, parent):
        self.parent = parent
        # display geometry
        self.width = 250
        self.height = 250
        #
        self.radius = 2
        # positioning
        self.x = 85
        self.y = 85
        # colour properties
        self.bc = '#212121'

        super().__init__(self.parent, self.width, 
            self.height, self.radius, self.x, 
            self.y, self.bc)


