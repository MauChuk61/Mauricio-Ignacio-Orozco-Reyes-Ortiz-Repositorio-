import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import math

datos_erlang = []

def cuadrados_medios():
    global datos_erlang
    datos_erlang = []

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

        salida.insert(tk.END, "=" * 70 + "\n")
        salida.insert(tk.END, "      MÉTODO DE CUADRADOS MEDIOS\n")
        salida.insert(tk.END, "      DISTRIBUCIÓN CONTINUA k-ERLANG\n")
        salida.insert(tk.END, "=" * 70 + "\n\n")

        salida.insert(tk.END, f"Parámetro k = {k}\n")
        salida.insert(tk.END, f"Parámetro λ = {lam}\n\n")

        salida.insert(tk.END, "FÓRMULA\n")
        salida.insert(tk.END, "X = -(1/λ) ln(R1 × R2 × ... × Rk)\n")
        salida.insert(tk.END, "=" * 70 + "\n\n")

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
                    f"R{j+1} = {r:.6f}   (Semilla={x})\n"
                )

                x = int(centro)

            x_erlang = -(1 / lam) * math.log(producto)

            datos_erlang.append(x_erlang)

            salida.insert(
                tk.END,
                f"\nProducto = {producto:.8f}\n"
            )

            salida.insert(
                tk.END,
                f"X{i+1} = -(1/{lam}) ln({producto:.8f}) = {x_erlang:.6f}\n"
            )

            salida.insert(tk.END, "-" * 70 + "\n")

    except ValueError:
        messagebox.showerror(
            "Error",
            "Ingrese únicamente datos numéricos."
        )


def mostrar_histograma():

    if len(datos_erlang) == 0:
        messagebox.showwarning(
            "Sin datos",
            "Primero genere los números."
        )
        return

    plt.figure(figsize=(8,5))

    plt.hist(
        datos_erlang,
        bins=10,
        color="skyblue",
        edgecolor="black"
    )

    plt.title("Histograma - Distribución k-Erlang")
    plt.xlabel("Valores de X")
    plt.ylabel("Frecuencia")
    plt.grid(True)

    plt.show()
# ------------------ VENTANA ------------------

ventana = tk.Tk()
ventana.title("Método de Cuadrados Medios - Distribución k-Erlang")
ventana.geometry("750x800")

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

# ------------------ k ------------------

tk.Label(
    ventana,
    text="Valor de k",
    font=("Arial",10,"bold")
).pack(pady=(10,0))

entrada_k = tk.Entry(
    ventana,
    width=20,
    font=("Arial",10)
)
entrada_k.pack(pady=5)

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

# ------------------ Área de texto ------------------

frame_texto = tk.Frame(ventana)
frame_texto.pack(
    pady=10,
    padx=10,
    fill=tk.BOTH,
    expand=True
)

scrollbar = tk.Scrollbar(frame_texto)
scrollbar.pack(
    side=tk.RIGHT,
    fill=tk.Y
)

salida = tk.Text(
    frame_texto,
    width=90,
    height=30,
    font=("Courier New",9),
    yscrollcommand=scrollbar.set
)

salida.pack(
    side=tk.LEFT,
    fill=tk.BOTH,
    expand=True
)

scrollbar.config(command=salida.yview)

ventana.mainloop()