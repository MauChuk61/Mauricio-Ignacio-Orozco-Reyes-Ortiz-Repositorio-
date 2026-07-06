import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import math

datos_exponenciales = []


def cuadrados_medios():

    global datos_exponenciales
    datos_exponenciales = []

    try:

        x = int(entrada_semilla.get())
        n = int(entrada_iteraciones.get())
        d = int(entrada_digitos.get())
        lam = float(entrada_lambda.get())

        if lam <= 0:
            messagebox.showerror(
                "Error",
                "Lambda debe ser mayor que cero."
            )
            return

        salida.delete("1.0", tk.END)

        salida.insert(tk.END,"="*70+"\n")
        salida.insert(tk.END,"      MÉTODO DE CUADRADOS MEDIOS\n")
        salida.insert(tk.END,"      DISTRIBUCIÓN CONTINUA EXPONENCIAL\n")
        salida.insert(tk.END,"="*70+"\n\n")

        salida.insert(tk.END,f"λ = {lam}\n\n")

        salida.insert(tk.END,"FÓRMULA\n")
        salida.insert(tk.END,"X = -(1/λ) ln(R)\n")
        salida.insert(tk.END,"="*70+"\n\n")

        for i in range(n):

            y = x**2

            s = str(y).zfill(2*d)

            inicio = d//2

            centro = s[inicio:inicio+d]

            r = int(centro)/(10**d)

            if r == 0:
                r = 0.0001

            x_exp = -(1/lam)*math.log(r)

            datos_exponenciales.append(x_exp)

            salida.insert(tk.END,f"Iteración {i+1}\n")
            salida.insert(tk.END,f"Semilla = {x}\n")
            salida.insert(tk.END,f"Cuadrado = {y}\n")
            salida.insert(tk.END,f"Cuadrado con ceros = {s}\n")
            salida.insert(tk.END,f"Dígitos centrales = {centro}\n")
            salida.insert(tk.END,f"R = {r:.6f}\n")
            salida.insert(
                tk.END,
                f"X{i+1} = -(1/{lam}) ln({r:.6f}) = {x_exp:.6f}\n"
            )
            salida.insert(tk.END,"-"*70+"\n")

            x = int(centro)

    except ValueError:

        messagebox.showerror(
            "Error",
            "Ingrese únicamente datos numéricos."
        )
# ------------------ HISTOGRAMA ------------------

def mostrar_histograma():

    if len(datos_exponenciales) == 0:
        messagebox.showwarning(
            "Sin datos",
            "Primero genere los números."
        )
        return

    plt.figure(figsize=(8,5))

    plt.hist(
        datos_exponenciales,
        bins=10,
        color="skyblue",
        edgecolor="black"
    )

    plt.title("Histograma - Distribución Exponencial")
    plt.xlabel("Valores")
    plt.ylabel("Frecuencia")
    plt.grid(axis="y", linestyle="--", alpha=0.7)

    plt.show()


# ------------------ VENTANA ------------------

ventana = tk.Tk()
ventana.title("Método de Cuadrados Medios - Distribución Continua Exponencial")
ventana.geometry("750x760")

# ------------------ Semilla ------------------

tk.Label(
    ventana,
    text="Semilla",
    font=("Arial",10,"bold")
).pack(pady=(10,0))

entrada_semilla = tk.Entry(
    ventana,
    width=20,
    font=("Arial",10)
)
entrada_semilla.pack(pady=5)

# ------------------ Iteraciones ------------------

tk.Label(
    ventana,
    text="Número de iteraciones",
    font=("Arial",10,"bold")
).pack(pady=(10,0))

entrada_iteraciones = tk.Entry(
    ventana,
    width=20,
    font=("Arial",10)
)
entrada_iteraciones.pack(pady=5)

# ------------------ Dígitos ------------------

tk.Label(
    ventana,
    text="Número de dígitos de la semilla",
    font=("Arial",10,"bold")
).pack(pady=(10,0))

entrada_digitos = tk.Entry(
    ventana,
    width=20,
    font=("Arial",10)
)
entrada_digitos.pack(pady=5)

# ------------------ Lambda ------------------

tk.Label(
    ventana,
    text="Valor de λ (Lambda)",
    font=("Arial",10,"bold")
).pack(pady=(10,0))

entrada_lambda = tk.Entry(
    ventana,
    width=20,
    font=("Arial",10)
)
entrada_lambda.pack(pady=5)

# ------------------ Botón Generar ------------------

tk.Button(
    ventana,
    text="Generar",
    command=cuadrados_medios,
    font=("Arial",10,"bold"),
    bg="#4CAF50",
    fg="white",
    padx=20,
    pady=5
).pack(pady=10)

# ------------------ Botón Histograma ------------------

tk.Button(
    ventana,
    text="Gráfico",
    command=mostrar_histograma,
    font=("Arial",10,"bold"),
    bg="#2196F3",
    fg="white",
    padx=20,
    pady=5
).pack(pady=5)
# ------------------ ÁREA DE TEXTO ------------------

frame_texto = tk.Frame(ventana)
frame_texto.pack(
    pady=10,
    padx=10,
    fill=tk.BOTH,
    expand=True
)

scrollbar = tk.Scrollbar(frame_texto)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

salida = tk.Text(
    frame_texto,
    width=90,
    height=28,
    font=("Courier New",9),
    yscrollcommand=scrollbar.set
)

salida.pack(
    side=tk.LEFT,
    fill=tk.BOTH,
    expand=True
)

scrollbar.config(command=salida.yview)

# ------------------ MAINLOOP ------------------

ventana.mainloop()      