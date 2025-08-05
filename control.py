import tkinter as tk
from slider_x import SliderX


class Control(tk.Frame):
    def __init__(self, parent, bg='#2A2A2A', height=20):
        """
        Clase que contiene todos los controles del reproductor
        """
        super().__init__(master=parent, bg=bg, height=height)
        self.parent = parent
        self.create_widgets()


    def create_widgets(self):
        """creacion de los widgets para player"""

        hb = 20
        bg_lb = '#1e1e1e'
        fg_lb = 'white'


        sbtn = dict(
            bg='#262626',
            fg='#BCBCBC',
            relief='flat',
            activebackground='black',
            activeforeground='white',
            highlightthickness=0,
            pady=0,
            width=2
        )
        slb = dict(
            fg=sbtn.get('fg'),
            bg=self['bg']
        )

        self.btn_stop = tk.Button(
            self, text='STOP', **sbtn
        )

        self.slider_volume = SliderX(self, height=hb, min_val=0, max_val=100, width=60, fg='#434E9F', bg='#303030')
        self.slider_volume.set_value(50)
        self.lb_volume = tk.Label(self, width=3, text='100', **slb)
        self.slider_time = SliderX(self, height=hb, min_val=0,max_val=100, fg='#8F3035', bg='#303030')
        self.lb_time = tk.Label(
            self, text='00:00:00.000', width=12, **slb
        )
        self.btn_play_pause = tk.Button(
            self, text='PLAY', **sbtn
        )

        self.btn_stop.grid(row=0, column=0, sticky='wens')
        self.slider_volume.grid(row=0, column=1, sticky='wens')
        self.lb_volume.grid(row=0, column=2, sticky='wens')
        self.slider_time.grid(row=0, column=3, sticky='wens')
        self.lb_time.grid(row=0, column=4, sticky='wens')
        self.btn_play_pause.grid(row=0, column=5, sticky='wens')
        self.grid_columnconfigure(3, weight=1)

    def volume_initial(self, value:int):
        self.slider_volume.set_value(value)
        self.lb_volume.config(text=value)

