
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

class Link():
    def __init__(self):
        self.window = Window(600, 600)
        self.display = None

        self.start_time = None
    
    def set_grid(self):
        start_grid = Grid(window, 250, 250, 2, 85, 85, '#212121')
        start_grid.grid_propagate(False)

        self.window.mainloop()

    '''
    def start_solve(self):
        self.start_time = time.perf_counter()
        self.display.destroy()
    '''