# -*- coding: utf-8 -*-
"""
Created on Mon Aug 18 10:53:28 2025

@author: marco
"""

import tkinter as tk



window = tk.Tk()

window.geometry("600x600")
window.title("GUI SEMAFORO")

if __name__ == "__main__":
    window.mainloop()
    
first_button = tk.Button(text="AccendiSemaforo!", command=first_print(x))

def first_print(x):
    text = "Hello World!"
    text_output = tk.Label(window, text=text, fg="red", font=("Helvetica", 16))
