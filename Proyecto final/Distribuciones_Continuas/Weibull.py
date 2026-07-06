import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import math

datos_weibull = []


def cuadrados_medios():

    global datos_weibull
    datos_weibull = []

    try:

        x = int(entrada_semilla.get())
        n = int(entrada_iteraciones.get())
        d = int(entrada_digitos.get())

        alpha = float(entrada_alpha.get())
        beta = float(entrada_beta.get())

        if alpha <= 0 or beta <= 0:
            messagebox.showerror("Error", "α y β deben ser mayores que 0")
            return

        salida.delete("1.0", tk.END)

        salida.insert(tk.END, "="*70+"\n")
        salida.insert(tk.END, "      MÉTODO DE CUADRADOS MEDIOS\n")
        salida.insert(tk.END, "      DISTRIBUCIÓN WEIBULL\n")
        salida.insert(tk.END, "="*70+"\n\n")

        salida.insert(tk.END, f"α (shape) = {alpha}\n")
        salida.insert(tk.END, f"β (scale) = {beta}\n\n")

        salida.insert(tk.END, "FÓRMULA WEIBULL\n")
        salida.insert(tk.END, "X = β (-ln(R))^(1/α)\n")
        salida.insert(tk.END, "="*70+"\n\n")

        for i in range(n):

            y = x ** 2
            s = str(y).zfill(2 * d)

            inicio = d // 2
            centro = s[inicio:inicio + d]

            r = int(centro) / (10 ** d)

            if r == 0:
                r = 0.0001

            x_weibull = beta * (-(math.log(r))) ** (1 / alpha)

            datos_weibull.append(x_weibull)

            salida.insert(tk.END, f"Iteración {i+1}\n")
            salida.insert(tk.END, f"Semilla = {x}\n")
            salida.insert(tk.END, f"R = {r:.6f}\n")
            salida.insert(tk.END, f"X = {x_weibull:.6f}\n")
            salida.insert(tk.END, "-"*70+"\n")

            x = int(centro)

    except ValueError:
        messagebox.showerror("Error", "Ingrese valores numéricos.")
def mostrar_histograma():

    if len(datos_weibull) == 0:
        messagebox.showwarning("Sin datos", "Genere primero los números.")
        return

    plt.figure(figsize=(8,5))

    plt.hist(
        datos_weibull,
        bins=12,
        color="skyblue",
        edgecolor="black"
    )

    plt.title("Histograma - Distribución Weibull")
    plt.xlabel("Valores")
    plt.ylabel("Frecuencia")
    plt.grid(True)

    plt.show()


# ---------------- VENTANA ----------------

ventana = tk.Tk()
ventana.title("Distribución Weibull - Cuadrados Medios")
ventana.geometry("750x850")


tk.Label(ventana, text="Semilla").pack()
entrada_semilla = tk.Entry(ventana)
entrada_semilla.pack()


tk.Label(ventana, text="Iteraciones").pack()
entrada_iteraciones = tk.Entry(ventana)
entrada_iteraciones.pack()


tk.Label(ventana, text="Dígitos").pack()
entrada_digitos = tk.Entry(ventana)
entrada_digitos.pack()


tk.Label(ventana, text="α (shape)").pack()
entrada_alpha = tk.Entry(ventana)
entrada_alpha.pack()


tk.Label(ventana, text="β (scale)").pack()
entrada_beta = tk.Entry(ventana)
entrada_beta.pack()


tk.Button(
    ventana,
    text="Generar",
    bg="green",
    fg="white",
    command=cuadrados_medios
).pack(pady=10)


tk.Button(
    ventana,
    text="Gráfico",
    bg="blue",
    fg="white",
    command=mostrar_histograma
).pack(pady=5)
frame_texto = tk.Frame(ventana)
frame_texto.pack(fill=tk.BOTH, expand=True)

scroll = tk.Scrollbar(frame_texto)
scroll.pack(side=tk.RIGHT, fill=tk.Y)

salida = tk.Text(
    frame_texto,
    width=90,
    height=25,
    font=("Courier New", 9),
    yscrollcommand=scroll.set
)

salida.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

scroll.config(command=salida.yview)

ventana.mainloop()