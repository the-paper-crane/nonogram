
# interface
import tkinter as tk
import customtkinter as ctk

# numerical
import time
import numpy as np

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


# template to create a ctk button for a grid
class Box(ctk.CTkButton):
    def __init__(self, parent, width, height, r, c):

        # attributes
        self.grid = parent
        # geometry
        self.box_width = width
        self.box_height = height

        # state
        self.is_flipped = 0

        # grid positioning
        self.row = r
        self.column = c
        # grid style
        self.grid_space = 0
        self.border_colour = '#303030'

        # colours
        # colour map to states in format: [(BOX, HOVER), ...]
        self.box_colour_map = [('#d6d6d6', '#c2c2c2'), ('#424242', '#525252')]
        self.start_box_colour, self.start_hover = self.box_colour_map[0]

        # instantiate a Box using ctk button super class
        super().__init__(self.grid, width = self.box_width, height = self.box_height, text = '',
        corner_radius = 0, fg_color = self.start_box_colour, hover_color = self.start_hover, 
        border_width = self.grid_space, border_color = self.border_colour, command = self.switch)
        # place in grid format
        super().grid(row = self.row, column = self.column)

    # toggle between Box states (select)
    def switch(self):
        # track the switch in attribute 'is_flipped'
        self.is_flipped = not(self.is_flipped)
        # selection to check Box state and set colours
        set_box_colour, set_hover_colour = self.box_colour_map[self.is_flipped]
        # configure instance's colour attributes
        self.configure(fg_color = set_box_colour, hover_color = set_hover_colour)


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


# template to create an interface button
class Select(ctk.CTkButton):
    def __init__(self, width, height, container, text, text_scale, back_colour,
        hover_colour, x_grid, y_grid, command = None):
        # command
        self.com = command
        # widget geometry
        self.width = width
        self.height = height
        # (place) coordinates
        self.x = x_grid
        self.y = y_grid        
        # parent
        self.parent = container
        # text
        self.text = text
        self.style = ('Noto Sans', text_scale, 'bold')
        # colours
        self.bc = back_colour
        self.hc = hover_colour

        super().__init__(self.parent, width = self.width, height = self.height, 
                        text = self.text, font = self.style, fg_color = self.bc, 
                        hover_color = self.hc, command = self.com)
        super().grid(row = self.x, column = self.y, padx = 43, pady = 2)


# template to create a set of options in a toggle
class Toggle(ctk.CTkSegmentedButton):
    def __init__(self, width, height, container, options, back_colour, 
            select_colour, unselected_colour, u_hover_colour, s_hover_colour,
            x_grid, y_grid):
        # state
        self.state = '2 x 2'
        # geometry
        self.width = width
        self.height = height
        # parent
        self.parent = container
        # text
        self.options = options
        # colour
        self.bc = back_colour
        self.sc = select_colour
        self.uc = unselected_colour
        self.shc = s_hover_colour
        self.uhc = u_hover_colour
        # position
        self.x = x_grid
        self.y = y_grid

        super().__init__(self.parent, width = self.width, height = self.height,
                    values = self.options, fg_color = self.bc, 
                    selected_color = self.sc, unselected_color = self.uc,
                    selected_hover_color = self.shc, unselected_hover_color = self.uhc)
        super().grid(row = self.x, column = self.y, padx = 70, pady = (35, 2))
        super().set(self.state)
    
    def set_state(self):
        self.state = self.get()


# template to check response to Set solution
class Submit(ctk.CTkButton):
    def __init__(self, parent, text, display_set, x_grid, y_grid):

        # attributes
        # parent widget
        self.container = parent

        self.display_set = display_set

        # geometry
        self.button_width = 60
        self.button_height = 60
        self.c_radius = 0

        # style properties
        self.button_colour = '#2D2D2D'
        self.hover = '#323232'

        # text
        self.text_contents = text

        # place
        self.x = x_grid
        self.y = y_grid
        
        # instantiate a ctk button using the super class
        super().__init__(self.container, width = self.button_width, height = self.button_height, 
        text = self.text_contents, corner_radius = self.c_radius, fg_color = self.button_colour, 
        hover_color = self.hover, command = self.set_check)
        # place using fixed coordinates
        super().grid(row = self.x, column = self.y, padx = 25, pady = 25)     

    # 
    def set_check(self):
        if convert_to_bitmap(self.display_set) == self.display_set.output_set_info()['Solution']:
            results_panel()
        else:
            print('-')


# template to create a ctk Frame for a grid of Boxes
class Grid(ctk.CTkFrame):
    def __init__(self, master, width, height, radius, x_grid, y_grid, colour):

        # attributes
        # parent object
        self.master = master

        # geometric properties
        self.frame_width = width
        self.frame_height = height
        self.c_radius = radius

        # colours
        self.back_colour = colour

        # placement
        self.x = x_grid
        self.y = y_grid

        # instantiate the ctk frame object
        super().__init__(master, width = self.frame_width, height = self.frame_height, 
        fg_color = self.back_colour, )
        # place in window using x, y coordinates
        super().grid(row = self.x, column = self.y, padx = 25, pady = 25)


# template to create a ctk Label for corresponding box patterns
class Label(ctk.CTkLabel):
    def __init__(self, parent, width, height, r, c):
        
        # attributes
        self.grid = parent
        # geometry
        self.label_width = width
        self.label_height = height

        # grid style

        # grid positioning
        self.row = r
        self.column = c

        # label style properties
        self.label_colour = '#ffffff'

        # instantiate a Label using ctk label super class
        super().__init__(self.grid, width = self.label_width, height = self.label_height, text = '')
        # place in grid format
        super().grid(row = self.row, column = self.column)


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


# a function to take a Set in bitmap form to convert into labels
def convert_to_labels(set_data):
    scale = len(set_data[0])
    contents = []
    #
    for r in range(scale):
        row = []
        count = 0
        for c in range(scale):
            count += set_data[r][c]
            if (set_data[r][c] != 1 or c == scale - 1) and count > 0:
                row.append(count)
                count = 0
        contents.append(row)
    return contents


# a function to enable vertical stacking in a label
def format_labels(n_list, separator):
    # convert the list integers to strings
    s_list = [str(n) for n in n_list]
    # output a formatted string using variable separator
    return separator.join(s_list)


# a function to convert a set object to a matrix of bits (bitmap)
def convert_to_bitmap(set_object):
    bits = []
    for box_list in set_object.set_list:
        local_bits = []
        for box in box_list:
            local_bits.append(box.is_flipped)
        bits.append(local_bits)
    return bits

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
    solution = np.random.randint(0, 2, size = (set_pass, set_pass)).tolist()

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