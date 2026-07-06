import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import math

datos_gamma = []


def cuadrados_medios():

    global datos_gamma
    datos_gamma = []

    try:

        x = int(entrada_semilla.get())
        n = int(entrada_iteraciones.get())
        d = int(entrada_digitos.get())
        k = int(entrada_k.get())
        lam = float(entrada_lambda.get())

        if k <= 0 or lam <= 0:
            messagebox.showerror(
                "Error",
                "k y λ deben ser mayores que cero."
            )
            return

        salida.delete("1.0", tk.END)

        salida.insert(tk.END, "="*70+"\n")
        salida.insert(tk.END, "      MÉTODO DE CUADRADOS MEDIOS\n")
        salida.insert(tk.END, "      DISTRIBUCIÓN CONTINUA GAMMA\n")
        salida.insert(tk.END, "="*70+"\n\n")

        salida.insert(tk.END, f"Parámetro k = {k}\n")
        salida.insert(tk.END, f"Parámetro λ = {lam}\n\n")

        salida.insert(tk.END, "FÓRMULA GAMMA\n")
        salida.insert(tk.END, "X = -(1/λ) ln(R1 × R2 × ... × Rk)\n")
        salida.insert(tk.END, "="*70+"\n\n")

        for i in range(n):

            producto = 1
            lista_r = []

            salida.insert(tk.END, f"ITERACIÓN {i+1}\n")

            for j in range(k):

                y = x ** 2
                s = str(y).zfill(2 * d)

                inicio = d // 2
                centro = s[inicio:inicio + d]

                r = int(centro) / (10 ** d)

                if r == 0:
                    r = 0.0001

                lista_r.append(r)
                producto *= r

                salida.insert(
                    tk.END,
                    f"R{j+1} = {r:.6f}  (semilla={x})\n"
                )

                x = int(centro)

            x_gamma = -(1 / lam) * math.log(producto)

            datos_gamma.append(x_gamma)

            salida.insert(tk.END, f"\nProducto = {producto:.8f}\n")
            salida.insert(
                tk.END,
                f"X = -(1/{lam}) ln({producto:.8f}) = {x_gamma:.6f}\n"
            )

            salida.insert(tk.END, "-"*70+"\n")

    except ValueError:
        messagebox.showerror("Error", "Ingrese valores numéricos.")
def mostrar_histograma():

    if len(datos_gamma) == 0:
        messagebox.showwarning("Sin datos", "Genere primero los números.")
        return

    plt.figure(figsize=(8,5))

    plt.hist(
        datos_gamma,
        bins=10,
        color="skyblue",
        edgecolor="black"
    )

    plt.title("Histograma - Distribución Gamma")
    plt.xlabel("Valores")
    plt.ylabel("Frecuencia")
    plt.grid(True)

    plt.show()


# ---------------- VENTANA ----------------

ventana = tk.Tk()
ventana.title("Distribución Gamma - Cuadrados Medios")
ventana.geometry("750x800")


tk.Label(ventana, text="Semilla", font=("Arial",10,"bold")).pack()
entrada_semilla = tk.Entry(ventana)
entrada_semilla.pack()


tk.Label(ventana, text="Iteraciones", font=("Arial",10,"bold")).pack()
entrada_iteraciones = tk.Entry(ventana)
entrada_iteraciones.pack()


tk.Label(ventana, text="Dígitos", font=("Arial",10,"bold")).pack()
entrada_digitos = tk.Entry(ventana)
entrada_digitos.pack()


tk.Label(ventana, text="k", font=("Arial",10,"bold")).pack()
entrada_k = tk.Entry(ventana)
entrada_k.pack()


tk.Label(ventana, text="λ", font=("Arial",10,"bold")).pack()
entrada_lambda = tk.Entry(ventana)
entrada_lambda.pack()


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
    yscrollcommand=scroll.set,
    font=("Courier New", 9)
)

salida.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

scroll.config(command=salida.yview)

ventana.mainloop()