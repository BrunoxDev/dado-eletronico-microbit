# Dado eletronico — Micro:bit (Python)
from microbit import *
import random

# Posicoes dos pontos de cada face na matriz 5x5
FACES = {
    1: [(2, 2)],
    2: [(0, 0), (4, 4)],
    3: [(0, 0), (2, 2), (4, 4)],
    4: [(0, 0), (4, 0), (0, 4), (4, 4)],
    5: [(0, 0), (4, 0), (2, 2), (0, 4), (4, 4)],
    6: [(0, 0), (4, 0), (0, 2), (4, 2), (0, 4), (4, 4)],
}

def mostrar(numero):
    display.clear()
    for x, y in FACES[numero]:
        display.set_pixel(x, y, 9)

def rolar():
    for _ in range(10):          # animacao de rolagem
        mostrar(random.randint(1, 6))
        sleep(80)
    resultado = random.randint(1, 6)
    mostrar(resultado)
    return resultado

display.scroll("DADO")
while True:
    if button_a.was_pressed() or accelerometer.was_gesture("shake"):
        rolar()
    sleep(50)
