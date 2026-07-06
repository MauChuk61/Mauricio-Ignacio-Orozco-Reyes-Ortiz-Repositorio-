import tkinter as tk
from tkinter import ttk, messagebox
import math
import matplotlib.pyplot as plt

intervalos = []
frecuencias = []

def calcular():
    global intervalos, frecuencias

    intervalos.clear()
    frecuencias.clear()

    try:
        datos = entrada_rn.get().split()
        rn = [float(x) for x in datos]

        n = int(entrada_n.get())

        m = int(math.sqrt(n))  # m = √n

        if len(rn) != n:
            messagebox.showerror(
                "Error",
                "La cantidad de RN debe ser igual a n."
            )
            return

        if any(x < 0 or x > 1 for x in rn):
            messagebox.showwarning(
                "Advertencia",
                "Existen valores fuera del rango [0,1]."
            )

        for fila in tabla.get_children():
            tabla.delete(fila)

        amplitud = 1 / m
        ei = n / m
        chi_total = 0

        for i in range(m):

            li = i * amplitud
            ls = li + amplitud

            intervalo_texto = f"[{i}/{m} , {(i+1)}/{m}] = {li:.2f} - {ls:.2f}"

            if i == m - 1:
                oi = sum(1 for x in rn if li <= x <= ls)
            else:
                oi = sum(1 for x in rn if li <= x < ls)

            intervalos.append(f"{li:.2f}-{ls:.2f}")
            frecuencias.append(oi)

            diferencia = (oi - ei) ** 2
            chi = diferencia / ei
            chi_total += chi

            tabla.insert(
                "",
                "end",
                values=(
                    intervalo_texto,
                    oi,
                    f"{ei:.2f}",
                    f"{diferencia:.2f}",
                    f"{chi:.4f}"
                )
            )

        # 🔥 RESULTADO CON m EXPLÍCITO
        resultado.config(
            text=f"m = √n = {m}   |   χ² = {chi_total:.4f}"
        )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Ingrese datos válidos."
        )


def mostrar_grafico():

    if not intervalos:
        messagebox.showerror(
            "Error",
            "Primero calcule la prueba."
        )
        return

    plt.figure(figsize=(8, 5))
    plt.bar(intervalos, frecuencias)

    plt.title("Prueba de Chi-Cuadrado")
    plt.xlabel("Intervalos")
    plt.ylabel("Frecuencia Observada (Oi)")
    plt.xticks(rotation=45)
    plt.grid(axis="y")

    plt.tight_layout()
    plt.show()


ventana = tk.Tk()
ventana.title("Prueba de Chi-Cuadrado")
ventana.geometry("900x500")

tk.Label(ventana, text="RN (separados por espacios)").pack()

entrada_rn = tk.Entry(ventana, width=90)
entrada_rn.pack()

tk.Label(ventana, text="n (cantidad de números)").pack()
entrada_n = tk.Entry(ventana)
entrada_n.pack()

tk.Button(
    ventana,
    text="Calcular Chi-Cuadrado",
    command=calcular
).pack(pady=10)

tk.Button(
    ventana,
    text="Mostrar Gráfico",
    command=mostrar_grafico
).pack(pady=5)

tabla = ttk.Treeview(
    ventana,
    columns=("Intervalo", "Oi", "Ei", "(Oi-Ei)^2", "Chi"),
    show="headings",
    height=10
)

tabla.heading("Intervalo", text="Intervalo [i/m]")
tabla.heading("Oi", text="Oi")
tabla.heading("Ei", text="Ei")
tabla.heading("(Oi-Ei)^2", text="(Oi-Ei)^2")
tabla.heading("Chi", text="Chi")

tabla.column("Intervalo", width=250)
tabla.column("Oi", width=80)
tabla.column("Ei", width=80)
tabla.column("(Oi-Ei)^2", width=120)
tabla.column("Chi", width=100)

tabla.pack()

resultado = tk.Label(
    ventana,
    text="χ² Calculado = ",
    font=("Arial", 12, "bold")
)

resultado.pack(pady=10)

ventana.mainloop()