import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import math

datos_normal = []


def cuadrados_medios():

    global datos_normal
    datos_normal = []

    try:

        x = int(entrada_semilla.get())
        n = int(entrada_iteraciones.get())
        d = int(entrada_digitos.get())

        mu = float(entrada_mu.get())
        sigma = float(entrada_sigma.get())

        if sigma <= 0:
            messagebox.showerror("Error", "σ debe ser mayor que 0")
            return

        salida.delete("1.0", tk.END)

        salida.insert(tk.END, "="*70+"\n")
        salida.insert(tk.END, "      MÉTODO DE CUADRADOS MEDIOS\n")
        salida.insert(tk.END, "      DISTRIBUCIÓN NORMAL (GAUSS)\n")
        salida.insert(tk.END, "="*70+"\n\n")

        salida.insert(tk.END, f"μ = {mu}\n")
        salida.insert(tk.END, f"σ = {sigma}\n\n")

        salida.insert(tk.END, "FÓRMULA BOX-MULLER\n")
        salida.insert(tk.END, "Z = sqrt(-2 ln(R1)) cos(2πR2)\n")
        salida.insert(tk.END, "X = μ + σZ\n")
        salida.insert(tk.END, "="*70+"\n\n")

        for i in range(n):

            # -------- R1 --------
            y1 = x ** 2
            s1 = str(y1).zfill(2 * d)
            c1 = s1[d//2:d//2 + d]
            r1 = int(c1) / (10 ** d)
            if r1 == 0:
                r1 = 0.0001

            x = int(c1)

            # -------- R2 --------
            y2 = x ** 2
            s2 = str(y2).zfill(2 * d)
            c2 = s2[d//2:d//2 + d]
            r2 = int(c2) / (10 ** d)
            if r2 == 0:
                r2 = 0.0001

            x = int(c2)

            # BOX-MULLER
            z = math.sqrt(-2 * math.log(r1)) * math.cos(2 * math.pi * r2)
            x_normal = mu + sigma * z

            datos_normal.append(x_normal)

            salida.insert(tk.END, f"Iteración {i+1}\n")
            salida.insert(tk.END, f"R1 = {r1:.6f}\n")
            salida.insert(tk.END, f"R2 = {r2:.6f}\n")
            salida.insert(tk.END, f"Z = {z:.6f}\n")
            salida.insert(tk.END, f"X = {x_normal:.6f}\n")
            salida.insert(tk.END, "-"*70+"\n")

    except ValueError:
        messagebox.showerror("Error", "Ingrese valores numéricos.")
def mostrar_histograma():

    if len(datos_normal) == 0:
        messagebox.showwarning("Sin datos", "Genere primero los números.")
        return

    plt.figure(figsize=(8,5))

    plt.hist(
        datos_normal,
        bins=12,
        color="skyblue",
        edgecolor="black"
    )

    plt.title("Histograma - Distribución Normal")
    plt.xlabel("Valores")
    plt.ylabel("Frecuencia")
    plt.grid(True)

    plt.show()


# ---------------- VENTANA ----------------

ventana = tk.Tk()
ventana.title("Distribución Normal - Cuadrados Medios")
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


tk.Label(ventana, text="Media μ").pack()
entrada_mu = tk.Entry(ventana)
entrada_mu.pack()


tk.Label(ventana, text="Desviación σ").pack()
entrada_sigma = tk.Entry(ventana)
entrada_sigma.pack()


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