
import tkinter as tk
from tkinter import messagebox

def acl():
    try:
        a = int(entrada_a.get())
        c = int(entrada_c.get())
        m = int(entrada_m.get())
        x0 = int(entrada_x0.get())
        n = int(entrada_n.get())

        salida.delete("1.0", tk.END)

        xi = x0
        for i in range(n):
            xi = (a * xi + c) % m
            ri = xi / (m - 1)

            salida.insert(
                tk.END,
                f"X{i+1}: {xi}, r{i+1}: {ri:.4f}\n"
            )

    except ValueError:
        messagebox.showerror("Error", "Ingrese únicamente números.")

# Ventana principal
ventana = tk.Tk()
ventana.title("Generador Congruencial Lineal (ACL)")
ventana.geometry("500x450")

tk.Label(ventana, text="Valor de a").pack()
entrada_a = tk.Entry(ventana)
entrada_a.pack()

tk.Label(ventana, text="Valor de c").pack()
entrada_c = tk.Entry(ventana)
entrada_c.pack()

tk.Label(ventana, text="Valor de m").pack()
entrada_m = tk.Entry(ventana)
entrada_m.pack()

tk.Label(ventana, text="Semilla (x0)").pack()
entrada_x0 = tk.Entry(ventana)
entrada_x0.pack()

tk.Label(ventana, text="Número de iteraciones").pack()
entrada_n = tk.Entry(ventana)
entrada_n.pack()

tk.Button(ventana, text="Generar", command=acl).pack(pady=10)

salida = tk.Text(ventana, width=60, height=15)
salida.pack()

ventana.mainloop()