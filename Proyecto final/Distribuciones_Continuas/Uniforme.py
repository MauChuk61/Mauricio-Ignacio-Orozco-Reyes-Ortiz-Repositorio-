import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

datos_uniformes = []

def cuadrados_medios():
    global datos_uniformes
    datos_uniformes = []  # Limpiar datos anteriores

    try:
        x = int(entrada_semilla.get())
        n = int(entrada_iteraciones.get())
        d = int(entrada_digitos.get())

        # Distribución uniforme continua estándar U(0,1)
        a = 0
        b = 1

        salida.delete("1.0", tk.END)

        # TÍTULO
        salida.insert(tk.END, "=" * 70 + "\n")
        salida.insert(tk.END, "   MÉTODO DE CUADRADOS MEDIOS\n")
        salida.insert(tk.END, "   DISTRIBUCIÓN CONTINUA UNIFORME\n")
        salida.insert(tk.END, "=" * 70 + "\n\n")

        # LÍMITES
        salida.insert(tk.END, "┌" + "─" * 68 + "┐\n")
        salida.insert(tk.END, f"│ LÍMITE INFERIOR (a) = {a:<45} │\n")
        salida.insert(tk.END, f"│ LÍMITE SUPERIOR (b) = {b:<45} │\n")
        salida.insert(tk.END, f"│ INTERVALO = [{a}, {b}]{' ' * 47} │\n")
        salida.insert(tk.END, "└" + "─" * 68 + "┘\n\n")

        salida.insert(tk.END, "FÓRMULA:\n")
        salida.insert(tk.END, "X = a + (b - a)R\n")
        salida.insert(tk.END, f"X = {a} + ({b} - {a})R = R\n\n")
        salida.insert(tk.END, "=" * 70 + "\n\n")

        for i in range(n):

            # Método de cuadrados medios
            y = x ** 2

            # Completa con ceros
            s = str(y).zfill(2 * d)

            # Extrae los dígitos centrales
            inicio = d // 2
            centro = s[inicio:inicio + d]

            # Número pseudoaleatorio
            r = int(centro) / (10 ** d)

            # Variable uniforme
            x_uniforme = a + (b - a) * r
            datos_uniformes.append(x_uniforme)

            salida.insert(tk.END, f"Iteración {i + 1}\n")
            salida.insert(tk.END, f"Semilla = {x}\n")
            salida.insert(tk.END, f"Cuadrado = {y}\n")
            salida.insert(tk.END, f"Cuadrado con ceros = {s}\n")
            salida.insert(tk.END, f"Dígitos centrales = {centro}\n")
            salida.insert(tk.END, f"R{i + 1} = {r:.4f}\n")
            salida.insert(
                tk.END,
                f"X{i + 1} = {a} + ({b} - {a}) × {r:.4f} = {x_uniforme:.4f}\n"
            )
            salida.insert(tk.END, "-" * 70 + "\n")

            # Nueva semilla
            x = int(centro)

    except ValueError:
        messagebox.showerror(
            "Error",
            "Ingrese únicamente valores numéricos."
        )


# ------------------ HISTOGRAMA ------------------

def mostrar_histograma():
    if len(datos_uniformes) == 0:
        messagebox.showwarning(
            "Sin datos",
            "Primero genere los números."
        )
        return

    plt.figure(figsize=(8,5))

    plt.hist(
        datos_uniformes,
        bins=10,
        color="skyblue",
        edgecolor="black"
    )

    plt.title("Histograma de Números Uniformes")
    plt.xlabel("Valores")
    plt.ylabel("Frecuencia")
    plt.xlim(0, 1)
    plt.grid(axis="y", linestyle="--", alpha=0.7)

    plt.show()


# ------------------ Ventana ------------------

ventana = tk.Tk()
ventana.title("Método de Cuadrados Medios - Distribución Uniforme Continua")
ventana.geometry("750x700")

tk.Label(
    ventana,
    text="Semilla",
    font=("Arial", 10, "bold")
).pack(pady=(10, 0))

entrada_semilla = tk.Entry(
    ventana,
    width=20,
    font=("Arial", 10)
)
entrada_semilla.pack(pady=5)

tk.Label(
    ventana,
    text="Número de iteraciones",
    font=("Arial", 10, "bold")
).pack(pady=(10, 0))

entrada_iteraciones = tk.Entry(
    ventana,
    width=20,
    font=("Arial", 10)
)
entrada_iteraciones.pack(pady=5)

tk.Label(
    ventana,
    text="Número de dígitos de la semilla",
    font=("Arial", 10, "bold")
).pack(pady=(10, 0))

entrada_digitos = tk.Entry(
    ventana,
    width=20,
    font=("Arial", 10)
)
entrada_digitos.pack(pady=5)

# Botón Generar
tk.Button(
    ventana,
    text="Generar",
    command=cuadrados_medios,
    font=("Arial", 10, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=20,
    pady=5
).pack(pady=10)

# Botón Histograma
tk.Button(
    ventana,
    text="Gráfico",
    command=mostrar_histograma,
    font=("Arial", 10, "bold"),
    bg="#2196F3",
    fg="white",
    padx=20,
    pady=5
).pack(pady=5)

# Área de texto
frame_texto = tk.Frame(ventana)
frame_texto.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(frame_texto)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

salida = tk.Text(
    frame_texto,
    width=80,
    height=28,
    font=("Courier New", 9),
    yscrollcommand=scrollbar.set
)
salida.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

scrollbar.config(command=salida.yview)

ventana.mainloop()