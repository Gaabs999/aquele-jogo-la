import tkinter as tk
from pathlib import Path
import subprocess
import sys
import json

processos = []
running = False

BASE_DIR = Path(__file__).resolve().parent

save = Path(BASE_DIR / "assets" / "saves" / "score.json")

with open(save, "r") as f:
    data = json.load(f)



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

window.update_idletasks()

# botões
btnGame1 = tk.Button(window, text="Ativar Minigame 1", command=lambda: [exec("global running\nrunning = True"), Minigame1()])
btnGame1.pack()

btnGame1Disable = tk.Button(window, text="Desativar Minigame 1", command=lambda: [exec("global running\nrunning = False"), KillProcess()])
btnGame1Disable.pack()

# labels

lblScore = tk.Label(window, text="Score:" + str(data["score"]))
lblScore.pack()


# caso de alguma merda:
window.bind("<Key>", lambda event: window.destroy())

# abrir json a cada 1 segundo pra ver se o score é igual a 10, se for ele acaba com a palhaçada
# e tbm atualiza a label
def step():

    global running

    with open(save, "r") as f:
        data = json.load(f)

    lblScore.config(text="Score:" + str(data["score"]))

    if data["score"] >= 10:

        with open (save, "w") as f:
            json.dump({"score": 0}, f)
        running = False
        KillProcess()

    
    window.after(100, step)



step()
window.mainloop()