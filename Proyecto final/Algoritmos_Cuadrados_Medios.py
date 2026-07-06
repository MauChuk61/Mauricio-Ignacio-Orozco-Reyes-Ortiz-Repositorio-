import tkinter as tk
from tkinter import messagebox

def cuadrados_medios():
    try:
        x = int(entrada_semilla.get())
        n = int(entrada_iteraciones.get())
        d = int(entrada_digitos.get())

        salida.delete("1.0", tk.END)

        for i in range(n):
            y = x ** 2
            s = str(y).zfill(2 * d)
            inicio = d // 2
            centro = s[inicio:inicio + d]
            r = int(centro) / (10 ** d)

            salida.insert(tk.END, f"Iteración {i+1}\n")
            salida.insert(tk.END, f"Cuadrado = {y}\n")
            salida.insert(tk.END, f"Centro = {centro}\n")
            salida.insert(tk.END, f"r{i+1} = {r}\n\n")

            x = int(centro)

    except ValueError:
        messagebox.showerror("Error", "Ingrese únicamente números.")

# Ventana principal
ventana = tk.Tk()
ventana.title("Método de Cuadrados Medios")
ventana.geometry("500x500")

tk.Label(ventana, text="Semilla").pack()
entrada_semilla = tk.Entry(ventana)
entrada_semilla.pack()

tk.Label(ventana, text="Iteraciones").pack()
entrada_iteraciones = tk.Entry(ventana)
entrada_iteraciones.pack()

tk.Label(ventana, text="Número de dígitos").pack()
entrada_digitos = tk.Entry(ventana)
entrada_digitos.pack()

tk.Button(ventana, text="Generar", command=cuadrados_medios).pack(pady=10)

salida = tk.Text(ventana, width=60, height=20)
salida.pack()

ventana.mainloop()