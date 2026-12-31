import tkinter as tk
from pathlib import Path
import subprocess
import sys

processos = []
running = False

BASE_DIR = Path(__file__).resolve().parent

def Minigame1():
    global running
    
    processos.append(subprocess.Popen([sys.executable, BASE_DIR / "popup.py"]))
    processos.append(subprocess.Popen([sys.executable, BASE_DIR / "kitty.py"]))
    


    if running == True:
        window.after(3000, loop)

def loop():
    global running

    if running == True:
        processos.append(subprocess.Popen([sys.executable, BASE_DIR / "popup.py"]))
        window.after(2000, loop)

def KillProcess():

    for processo in processos:
        if processo.poll() is None:
            processo.terminate()

    processos.clear()


window = tk.Tk()
window.geometry("400x300")
window.title("Debug")

btnGame1 = tk.Button(window, text="Ativar Minigame 1", command=lambda: [exec("global running\nrunning = True"), Minigame1()])
btnGame1.pack()

btnGame1Disable = tk.Button(window, text="Desativar Minigame 1", command=lambda: [exec("global running\nrunning = False"), KillProcess()])
btnGame1Disable.pack()


# caso de alguma merda:
window.bind("<Key>", lambda event: window.destroy())






window.mainloop()