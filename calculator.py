# -*- coding: utf-8 -*-
"""
Created on Mon Aug 11 14:41:53 2025

@author: marco
"""
import tkinter as tk

def on_click():
    label.config(text="Ciao, mondo!")

root = tk.Tk()
root.title("Esempio Tkinter")


label = tk.Label(root, text="Benvenuto!")
label.pack()

button = tk.Button(root, text="Cliccami", command=on_click)
button.pack()

root.mainloop()
