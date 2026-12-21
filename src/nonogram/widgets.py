
import tkinter as tk
import customtkinter as ctk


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
        self.display = display_set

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
        if is_solved(self.display.convert_to_bitmap(), self.display.solution):
            results_panel()
        else:
            print('-')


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


# template to create a ctk Frame for either a grid
# of Boxes or a display screen
class Frame(ctk.CTkFrame):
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
