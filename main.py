import ctypes
from ctypes import wintypes

import time
import random

# from ctypes import wintypes

# ctypes.windll.user32.MessageBoxW(0, "Teste", "Aviso:", 0)

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import pygame as pg
print("Pygame exportado.")




def tremer_janela(intensidade=10, duracao=0.5):
    user32 = ctypes.windll.user32

    hwnd = user32.GetActiveWindow()

    rect = ctypes.wintypes.RECT()
    user32.GetWindowRect(hwnd, ctypes.byref(rect))

    x = rect.left
    y = rect.top

    inicio = time.time()

    while time.time() - inicio < duracao:
        dx = random.randint(-intensidade, intensidade)
        dy = random.randint(-intensidade, intensidade)

        user32.SetWindowPos(
            hwnd, 0,
            x + dx, y + dy,
            0, 0,
            0x0001 | 0x0004
        )

        time.sleep(0.02)

    user32.SetWindowPos(
        hwnd, 0,
        x, y,
        0, 0,
        0x0001 | 0x0004)








pg.init() # inicia pygame (pg)



screen = pg.display.set_mode((400, 300)) # escolhe o tamanho da janela

print("Código Inicial Iniciado.")



running = True
while running: # enquanto estiver rodando:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if event.type == pg.KEYUP:
            if event.key == pg.K_e:
                running = False

            if event.key == pg.K_q:
                tremer_janela(60, 0.5)
        
    pg.display.flip()