import os
import sys
import tkinter as tk
from pathlib import Path
from control import Control


class Ventana(tk.Tk):
    def __init__(self, *args, **kw):
        super().__init__(*args, **kw)
        self.__cnf_ventana()

    def __cnf_ventana(self):
        self.control = Control(self)
        self.control.grid(row=0, column=0, sticky='wens')
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        
        self.control.volume_initial(30)



if __name__=="__main__":
    vn = Ventana()
    vn.title('Test Widgets')
    vn.geometry('450x50')
    vn.mainloop()