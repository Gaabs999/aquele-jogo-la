# esse arquivo era o principal mesmo, mas decidi mudar
# pro popup não ficar se mexendo pq aí é apelão demais
# e eu não deletei esse arquivo pq eu quero reusar umas coisas dele



# no começo eu ia usar pyside6, mas pqp bglh dificil da porra
# tkinter eh 1000x melhor
import random
from pathlib import Path
from PIL import Image, ImageTk
import tkinter as tk
import sys
import subprocess
import os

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

# velocidade

x = 200
y = 200

velX = random.randint(5, 5)
velY = random.randint(5, 5)



BASE_DIR = Path(__file__).resolve().parent


# funções

def caos():
    org = os.path.join(BASE_DIR, "assets", "videos", "rickroll.mp4")
    os.startfile(org)  
    subprocess.Popen([sys.executable, BASE_DIR / "popup.py"]) 




window = tk.Tk() # criar janela

# configurar janela
window.title("Popup")
window.geometry('300x250')
window.update_idletasks()

# altera posição da janela pra 200x200
window.geometry("+200+200")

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

btnNao = tk.Button(window, text="Não", font=("Arial", 20), command=lambda: window.destroy())
btnNao.place(relx=0.4, rely=0.7, anchor="center")

# caso de alguma merda:
window.bind("<Key>", lambda event: window.destroy())

# debug

print(frase)

# loop da janela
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