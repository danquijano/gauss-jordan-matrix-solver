import tkinter as tk

from model.LinearSystemModel import LinearSystemModel
from view.LinearSystemView import LinearSystemView
from controller.LinearSystemController import LinearSystemController

if __name__ == "__main__":
    root = tk.Tk()

    model = LinearSystemModel()
    view = LinearSystemView(root)
    controller = LinearSystemController(model, view)

    root.mainloop()
