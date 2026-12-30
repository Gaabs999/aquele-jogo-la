# no começo eu ia usar pyside6, mas pqp bglh dificil da porra
# tkinter eh 1000x melhor

from pathlib import Path
from PIL import Image, ImageTk
import tkinter as tk

BASE_DIR = Path(__file__).resolve().parent


window = tk.Tk() # criar janela

# configurar janela
window.title("Popup")
window.geometry('300x250')

# conteudo da janela
tkwarning = ImageTk.PhotoImage(Image.open(BASE_DIR / "assets" / "images" / "warning.png"))
warning = tk.Label(window, image=tkwarning)

warning.pack(padx=0, pady=20)

# loop da janela
window.mainloop()