
import tkinter as tk
import customtkinter as ctk

from widgets import Box, Label
from hints import convert_to_labels, format_labels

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
