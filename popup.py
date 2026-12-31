import random
from pathlib import Path
from PIL import Image, ImageTk
import tkinter as tk
import os
import ctypes
import time
import json

BASE_DIR = Path(__file__).resolve().parent

save = Path(BASE_DIR / "assets" / "saves" / "score.json")

# nao me julga, esse é o meu jeito q eu faço, nao vai brigar comigo
# seu filho da puta, eu sei q ta feio, mas eu sou feio tbm então
# fodase

frase = random.randint(1, 4)

if frase == 1:
    frase = "Comece a investir em criptomoedas e fique rico em 2 semanas!!!"

if frase == 2:
    frase = "Seu computador está lento? Clique aqui e baixe o melhor antivírus do mundo!!"

if frase == 3:
    frase = "Mães solteiras estão te esperando!!"

if frase == 4:
    frase = "Você foi selecionado para ganhar um iPhone 15 Pro Max! Clique aqui para resgatar!!!!"


x = random.randint(200, 1200)
y = random.randint(200, 500)


# funções
def caos():
    org = os.path.join(BASE_DIR, "assets", "videos", "rickroll.mp4")
    os.startfile(org)  


def tremer_janela(intensidade=10):
    x = window.winfo_x()
    y = window.winfo_y()

    def tremer():
        dx = random.randint(-intensidade, intensidade)
        dy = random.randint(-intensidade, intensidade)

        window.geometry(f"+{x + dx}+{y + dy}")

        window.after(20, tremer)

    tremer()

# aumentar 1 no score, salvar no save.json e fechar a janela
def salvarScore():
    if save.exists():
        with open(save, "r") as f:
            data = json.load(f)
    else:
        data = {"score": 0}

    data["score"] += 1

    with open(save, "w") as f:
        json.dump(data, f)

    window.destroy()


window = tk.Tk() # criar janela

# configurar janela
window.title("Popup")
window.geometry('300x250')

# altera posição da janela pra 200x200
window.geometry(f"+{x}+{y}")

window.update_idletasks()

# conteudo da janela ######################################################


# mostrar o ícone de aviso
tkwarning = ImageTk.PhotoImage(Image.open(BASE_DIR / "assets" / "images" / "warning.png"))
warning = tk.Label(window, image=tkwarning)
warning.pack(padx=0, pady=20)

# mostrar o texto
texto = tk.Label(window, text=frase, wraplength=300)
texto.pack()

# botões

btnSim = tk.Button(window, text="Sim", font=("Arial", 30), command=lambda: [caos()])
btnSim.place(relx=0.7, rely=0.7, anchor="center")

btnNao = tk.Button(window, text="Não", font=("Arial", 10), command=lambda: [salvarScore()])
btnNao.place(relx=0.3, rely=0.7, anchor="center")

# caso de alguma merda:
window.bind("<Key>", lambda event: window.destroy())

# debug

# btnTremer = tk.Button(window, text="Tremer", font=("Arial", 10), command=lambda: tremer_janela(15, 1))
# btnTremer.place(relx=0.5, rely=0.8, anchor="center")

tremer_janela(5)
window.mainloop()