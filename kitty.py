# configuração inicial
from pathlib import Path
from PIL import Image, ImageTk
import tkinter as tk
import random

BASE_DIR = Path(__file__).resolve().parent


x = 200
y = 200

velX = random.randint(5, 5)
velY = random.randint(5, 5)



window = tk.Tk()

window.title("Gatinho :3")
window.geometry('300x300')
window.geometry("+200+200")

window.update_idletasks()

# mostrar gatinho
tkKitty = ImageTk.PhotoImage(Image.open(BASE_DIR / "assets" / "images" / "kitty.png"))
Kitty = tk.Label(window, image=tkKitty)
Kitty.pack()

# caso de alguma merda:
window.bind("<Key>", lambda event: window.destroy())


def every_frame():
    # mover a janela
    global velX, velY, x, y

    x += velX
    y += velY


    window.geometry(f"+{int(x)}+{int(y)}")


    if x <= 0:
        x = 0
        velX = abs(velX)

    elif x >= window.winfo_screenwidth() - window.winfo_width():
        x = window.winfo_screenwidth() - window.winfo_width()
        velX = -abs(velX)


    if y <= 0:
        y = 0
        velY = abs(velY)

    elif y >= window.winfo_screenheight() - window.winfo_height():
        y = window.winfo_screenheight() - window.winfo_height()
        velY = -abs(velY)

    window.after(10, every_frame)


every_frame()
window.mainloop()