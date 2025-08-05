import tkinter as tk
from tkinter import Canvas


class SliderX:
    def __init__(self, parent, height=30, min_val=0, max_val=100, width=-1, fg='red', bg='gray20'):
        """
        Slider que se expande automÃ¡ticamente con fill='x' o con ancho fijo
        
        Args:
            parent: Widget padre donde se coloca el slider
            height: Alto del slider
            min_val: Valor mÃ­nimo
            max_val: Valor mÃ¡ximo
            width: Ancho del slider (-1 para expandible, otro valor para ancho fijo)
        """
        self.parent = parent
        self.height = height
        self.min_val = min_val
        self.max_val = max_val
        self.current_val = min_val
        self.fixed_width = width if width != -1 else None
        self.fg = fg
        self.bg = bg
        
        # Dimensiones del boton deslizante
        self.slider_radius = 8
        self.track_height = 4
        
        # Variables para el arrastre
        self.dragging = False
        
        # Callback que se ejecuta cuando cambia el valor
        self.callback = None
        self.drag_start_callback = None  # Callback cuando inicia arrastre
        self.drag_end_callback = None    # Callback cuando termina arrastre
        
        # Crear el canvas
        if self.fixed_width:
            # Ancho fijo
            self.canvas = Canvas(
                parent, 
                height=height,
                width=self.fixed_width,
                bg=bg,
                highlightthickness=0
            )
            self.current_width = self.fixed_width
        else:
            # Ancho expandible
            self.canvas = Canvas(
                parent, 
                height=height,
                bg=bg,
                highlightthickness=0
            )
            self.current_width = 300  # Ancho inicial por defecto
            # Vincular evento de redimensionamiento solo si es expandible
            self.canvas.bind('<Configure>', self.on_canvas_resize)
        
        self.bind_events()
    
    def on_canvas_resize(self, event):
        """Se ejecuta cuando el canvas cambia de tamaÃ±o (solo para sliders expandibles)"""
        if not self.fixed_width and event.width != self.current_width:
            self.current_width = event.width
            self.draw_slider()
    
    def get_current_width(self):
        """Obtiene el ancho actual del canvas"""
        if self.fixed_width:
            return self.fixed_width
        
        width = self.canvas.winfo_width()
        return max(width, 100) if width > 1 else self.current_width
    
    def draw_slider(self):
        """Dibuja el slider completo usando el ancho actual"""
        self.canvas.delete("all")
        
        width = self.get_current_width()
        slider_x = self.value_to_x(self.current_val, width)
        
        center_y = self.height // 2
        track_y1 = center_y - self.track_height // 2
        track_y2 = center_y + self.track_height // 2
        
        # Pista de fondo
        self.canvas.create_rectangle(
            10, track_y1, width - 10, track_y2,
            fill='#4a4a4a', outline='', tags='track_bg'
        )
        
        # Color del slider (azul para tiempo, verde para volumen)
        # color = '#0078d4' if not self.fixed_width else '#00ff00'
        color = self.fg
        
        # Pista de progreso
        if slider_x > 10:
            self.canvas.create_rectangle(
                10, track_y1-1, slider_x, track_y2+1,
                fill=color, outline='black', tags='track_progress'
            )
        
        # Boton deslizante
        self.canvas.create_rectangle(
            slider_x - (self.slider_radius-3),
            center_y - (self.slider_radius),
            slider_x + (self.slider_radius-3),
            center_y + (self.slider_radius),
            fill=color, outline='gray10', width=1, tags='slider_button'
        )
    
    def value_to_x(self, value, width=None):
        """Convierte un valor a posicion X en el canvas"""
        if width is None:
            width = self.get_current_width()
        
        usable_width = width - 20
        ratio = (value - self.min_val) / (self.max_val - self.min_val)
        return 10 + (ratio * usable_width)
    
    def x_to_value(self, x):
        """Convierte posicion X del canvas a valor"""
        width = self.get_current_width()
        x = max(10, min(x, width - 10))
        
        usable_width = width - 20
        ratio = (x - 10) / usable_width
        value = self.min_val + (ratio * (self.max_val - self.min_val))
        return max(self.min_val, min(self.max_val, value))
    
    def bind_events(self):
        """Vincula los eventos del mouse"""
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.canvas.bind("<Enter>", self.on_enter)
        self.canvas.bind("<Leave>", self.on_leave)
    
    def on_click(self, event):
        """Maneja el click del mouse"""
        self.dragging = True
        if self.drag_start_callback:
            self.drag_start_callback()
        
        new_value = self.x_to_value(event.x)
        self.set_value(new_value)
    
    def on_drag(self, event):
        """Maneja el arrastre del slider"""
        if self.dragging:
            new_value = self.x_to_value(event.x)
            self.set_value(new_value)
    
    def on_release(self, event):
        """Maneja cuando se suelta el mouse"""
        if self.dragging:
            self.dragging = False
            if self.drag_end_callback:
                self.drag_end_callback()
    
    def on_enter(self, event):
        """Cambia cursor cuando entra al slider"""
        self.canvas.config(cursor="hand2")
    
    def on_leave(self, event):
        """Restaura cursor cuando sale del slider"""
        self.canvas.config(cursor="")
    
    def set_value(self, value):
        """Establece el valor del slider"""
        old_value = self.current_val
        self.current_val = max(self.min_val, min(self.max_val, value))
        
        if old_value != self.current_val:
            self.draw_slider()
            if self.callback:
                self.callback(self.current_val)
    
    def get_value(self):
        """Obtiene el valor actual del slider"""
        return self.current_val
    
    def set_callback(self, callback_func):
        """Establece la funcion que se ejecuta cuando cambia el valor"""
        self.callback = callback_func
    
    def set_drag_callbacks(self, start_callback=None, end_callback=None):
        """Establece callbacks para inicio y fin de arrastre"""
        self.drag_start_callback = start_callback
        self.drag_end_callback = end_callback
    
    def pack(self, **kwargs):
        """Empaqueta el canvas"""
        return self.canvas.pack(**kwargs)
    
    def grid(self, **kwargs):
        """Coloca el canvas en grid"""
        return self.canvas.grid(**kwargs)