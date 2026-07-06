import tkinter as tk
from tkinter import messagebox
import math

def limite_inferior():
    try:
        m = int(entrada_m.get())
        li = 0.5 - (1.96 / math.sqrt(12 * m))
        resultado_li.config(text=f"Límite Inferior (LI): {li:.5f}")
    except ValueError:
        messagebox.showerror("Error", "Ingrese un valor válido para m.")

def limite_superior():
    try:
        m = int(entrada_m.get())
        ls = 0.5 + (1.96 / math.sqrt(12 * m))
        resultado_ls.config(text=f"Límite Superior (LS): {ls:.5f}")
    except ValueError:
        messagebox.showerror("Error", "Ingrese un valor válido para m.")

ventana = tk.Tk()
ventana.title("Cálculo de Límites")
ventana.geometry("400x250")

tk.Label(ventana, text="Tamaño de la muestra (m)").pack(pady=5)

entrada_m = tk.Entry(ventana)
entrada_m.pack()

# Botón para calcular LI
tk.Button(
    ventana,
    text="Límite Inferior",
    command=limite_inferior
).pack(pady=5)

resultado_li = tk.Label(ventana, text="")
resultado_li.pack()

# Botón para calcular LS
tk.Button(
    ventana,
    text="Límite Superior",
    command=limite_superior
).pack(pady=5)

resultado_ls = tk.Label(ventana, text="")
resultado_ls.pack()

ventana.mainloop()