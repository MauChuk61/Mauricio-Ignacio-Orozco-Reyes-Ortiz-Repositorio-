
import tkinter as tk
from tkinter import messagebox

def multiplicador_constante():
    try:
        a = int(entrada_a.get())
        x0 = int(entrada_x0.get())
        n = int(entrada_n.get())
        d = int(entrada_d.get())

        salida.delete("1.0", tk.END)

        for i in range(n):
            y = a * x0
            s = str(y).zfill(2 * d)
            centro = s[d // 2 : d // 2 + d]
            r = int(centro) / (10 ** d)

            salida.insert(tk.END, f"Iteración {i+1}\n")
            salida.insert(tk.END, f"Multiplicación = {y}\n")
            salida.insert(tk.END, f"Centro = {centro}\n")
            salida.insert(tk.END, f"r{i+1} = {r:.4f}\n\n")

            x0 = int(centro)

    except ValueError:
        messagebox.showerror("Error", "Ingrese únicamente números.")

# Ventana principal
ventana = tk.Tk()
ventana.title("Método del Multiplicador Constante")
ventana.geometry("500x500")

tk.Label(ventana, text="Constante (a)").pack()
entrada_a = tk.Entry(ventana)
entrada_a.pack()

tk.Label(ventana, text="Semilla (x0)").pack()
entrada_x0 = tk.Entry(ventana)
entrada_x0.pack()

tk.Label(ventana, text="Número de iteraciones").pack()
entrada_n = tk.Entry(ventana)
entrada_n.pack()

tk.Label(ventana, text="Número de dígitos").pack()
entrada_d = tk.Entry(ventana)
entrada_d.pack()

tk.Button(ventana, text="Generar", command=multiplicador_constante).pack(pady=10)

salida = tk.Text(ventana, width=60, height=18)
salida.pack()

ventana.mainloop()