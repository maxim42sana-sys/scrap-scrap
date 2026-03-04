import requests
import tkinter as tk
from bs4 import BeautifulSoup
import pygame as pg
from copy import copy
import time

def split(string, *seps):
    res = []
    a = ""
    for s in string:
        a += s
        for ss in seps:
            if s == ss:
                res.append(a)
                a = ""
    return res

def main():
    time.sleep(0.1)
    pg.init()
    g = globals()
    site = requests.get(g["inp"].get())
    soup = BeautifulSoup(site.text, "html.parser")
    text = soup.find_all(g["btn"].get())
    final_text = []
    screen = pg.display.set_mode((1000,800))
    pg.display.set_caption("текст")
    font = pg.font.Font(None,20)
    pos = [0,0]
    time.sleep(0.1)

    for element in text:
        final_text.extend(split(element.get_text(), "\n", "|")) if not (element.get_text() in ["", " "]) else 0

    time.sleep(0.1)

    full_surface = []
    for text in final_text:
        full_surface.append(font.render(text, True, "black"))
        time.sleep(0.01)

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                return

        screen.fill("white")
        keys = pg.key.get_pressed()

        if keys[pg.K_LEFT]:
            pos[0] += 10
        elif keys[pg.K_RIGHT]:
            pos[0] -= 10
        if keys[pg.K_UP]:
            pos[1] += 10
        elif keys[pg.K_DOWN]:
            pos[1] -= 10

        x = pos[0]
        y = copy(pos[1])

        for surf in full_surface:
            screen.blit(surf, (x,y))
            y += 20

        pg.display.flip()
        pg.time.delay(40)


root = tk.Tk()
root.geometry("500x500")
root.title("скрап-скрап")

tk.Label(root,text="введите URL").pack()

inp = tk.Entry(root)
inp.config(width=20)
inp.pack()

tk.Label(root,text="введите тег").pack()

btn = tk.Entry(root)
btn.config(width=10)
btn.pack()

cnp = tk.Button(root, text="продолжить", command=main)
cnp.pack()

root.mainloop()