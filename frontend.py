# Source - https://stackoverflow.com/a/30045893
# Posted by Arthur Vaïsse
# Retrieved 2026-03-30, License - CC BY-SA 3.0

from tkinter import *


class Cell:
    alive = "white"
    dead = "black"
    FILLED_COLOR_BORDER = "white"
    EMPTY_COLOR_BORDER = "white"

    def __init__(self, master, x, y, size):
        """Constructor of the object called by Cell(...)"""
        self.master = master
        self.x_coordinate = x
        self.y_coordinate = y
        self.size = size
        self.is_alive = False
        self.neighbours = []

    def _switch(self):
        """Switch if the cell is filled or not."""
        self.is_alive = not self.is_alive

    def draw(self):
        """order to the cell to draw its representation on the canvas"""
        if self.master != None:
            fill = Cell.alive
            outline = Cell.FILLED_COLOR_BORDER

            if not self.is_alive:
                fill = Cell.dead
                outline = Cell.EMPTY_COLOR_BORDER

            xmin = self.x_coordinate * self.size
            xmax = xmin + self.size
            ymin = self.y_coordinate * self.size
            ymax = ymin + self.size

            self.master.create_rectangle(
                xmin, ymin, xmax, ymax, fill=fill, outline=outline
            )

    # def get_number_of_alive_neighbour(self, grid: CellGrid):
    #     range = [-1,0,1]
    #     for x in self.x_coordinate +range:
    #         if x<0 or x>

    # def get_neighbours(self, grid: CellGrid):
    #     for x_adjustments in self.x_coordinate + [-1, 0, 1]:
    #         for y_adjustments in self.y_coordinate[-1, 0, 1]:
    #             if not (
    #                 (
    #                     (x_adjustments, y_adjustments)
    #                     == (self.x_coordinate, self.y_coordinate)
    #                 )
    #                 or (x_adjustments < 0 or x_adjustments >= grid.x_max)
    #                 or (y_adjustments < 0 or y_adjustments >= grid.y_max)
    #             ):
    #                 self.neighbours.append(grid.grid[(x_adjustments, y_adjustments)])


class CellGrid(Canvas):
    def __init__(self, master, rowNumber, columnNumber, cellSize, *args, **kwargs):
        Canvas.__init__(
            self,
            master,
            width=cellSize * columnNumber,
            height=cellSize * rowNumber,
            *args,
            **kwargs,
        )

        self.cellSize = cellSize
        self.x_max = columnNumber
        self.y_max = rowNumber

        self.grid = {}
        for y in range(self.y_max):
            for x in range(self.x_max):
                self.grid[(x, y)] = Cell(self, x, y, cellSize)

        # memorize the cells that have been modified to avoid many switching of state during mouse motion.
        self.switched = []

        # bind click action
        self.bind("<Button-1>", self.handleMouseClick)
        # bind moving while clicking
        self.bind("<B1-Motion>", self.handleMouseMotion)
        # bind release button action - clear the memory of midified cells.
        self.bind("<ButtonRelease-1>", lambda event: self.switched.clear())

        self.draw()

    def draw(self):
        for _, cell in self.grid.items():
            cell.draw()

    def _eventCoords(self, event):
        row = int(event.y / self.cellSize)
        column = int(event.x / self.cellSize)
        return row, column

    def handleMouseClick(self, event):
        y, x = self._eventCoords(event)
        cell = self.grid[(x, y)]
        cell._switch()
        cell.draw()
        # add the cell to the list of cell switched during the click
        self.switched.append(cell)

    def handleMouseMotion(self, event):
        row, column = self._eventCoords(event)
        cell = self.grid[row][column]

        if cell not in self.switched:
            cell._switch()
            cell.draw()
            self.switched.append(cell)


if __name__ == "__main__":
    app = Tk()

    grid = CellGrid(app, 50, 50, 10)
    grid.pack()

    app.mainloop()
