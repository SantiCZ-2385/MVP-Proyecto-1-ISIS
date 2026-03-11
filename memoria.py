# -*- coding: utf-8 -*-
"""
Created on Mon Mar  9 20:07:13 2026

@author: saman
"""

import tkinter as tk
import random

# la ventana del juego
ventana=tk.Tk()
ventana.title("Juego de Memoria")

#configuracion del texto 
mensaje=tk.Label(ventana, text="", font=("Arial", 16))
mensaje.grid(row=4, column=0, columnspan=4)

#los sprites
frutas=["manzana.png",
        "banano.png",
        "cereza.png",
        "uva.png",
        "sandia.png",
        "piña.png",
        "kiwi.png",
        "mango.png"
        ]

#crear cartas y ordenarlas al azar.
cartas=frutas * 2
random.shuffle(cartas)

#cargar los sprites
imagenes={}
for i in frutas:
    imagenes[i]=tk.PhotoImage(file=i)

#cartas escondidas
reversa=tk.PhotoImage(width=100, height=100)

#cubiertas, seleccionadas y descubiertas
botones=[]
seleccionadas=[]
descubiertas=[False]*16

#funcionalidad del click
def click(indice):
    if descubiertas[indice] or indice in seleccionadas:
        return

    botones[indice].config(image=imagenes[cartas[indice]])
    seleccionadas.append(indice)

    if len(seleccionadas)==2:
        ventana.after(800, comprobar)

#verificar si gana
def comprobar():
    global seleccionadas

    a,b=seleccionadas

    if cartas[a] == cartas[b]:
        descubiertas[a] = True
        descubiertas[b] = True
    else:
        botones[a].config(image=reversa)
        botones[b].config(image=reversa)

    seleccionadas = []

    if all(descubiertas):
        mensaje.config(text="Victoria :)")

#utilizar las cartas para crear el tablero
for i in range(16):
    boton=tk.Button(ventana, image=reversa, width=100, height=100,
                      command=lambda i=i: click(i))
    boton.grid(row=i//4, column=i%4)
    botones.append(boton)

ventana.mainloop()