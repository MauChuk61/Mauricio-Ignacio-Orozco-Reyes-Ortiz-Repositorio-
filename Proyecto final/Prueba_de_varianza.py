import tkinter as tk
from tkinter import messagebox
from scipy.stats import chi2

# Variable global para guardar la varianza
varianza = None

# ==========================
# Calcular Varianza Muestral
# ==========================
def calcular_varianza():
    global varianza

    try:
        datos = entrada_rn.get().split()
        numeros = [float(x) for x in datos]

        media = float(entrada_media.get())
        n = int(entrada_n.get())

        if len(numeros) != n:
            messagebox.showerror(
                "Error",
                "La cantidad de RN debe ser igual a n."
            )
            return

        suma = 0

        for x in numeros:
            suma += (x - media) ** 2

        varianza = suma / (n - 1)

        lbl_varianza.config(
            text=f"Varianza muestral: {varianza:.6f}"
        )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Ingrese valores válidos."
        )

# ==========================
# Calcular Límite Inferior
# ==========================
def calcular_li():

    if varianza is None:
        messagebox.showerror(
            "Error",
            "Primero calcule la varianza."
        )
        return

    try:
        alpha = float(entrada_alpha.get())
        n = int(entrada_n.get())

        gl = n - 1

        # Fórmula mostrada por tu profesor
        li = chi2.ppf(1 - alpha / 2, gl) / (12 * gl)

        lbl_li.config(
            text=f"Límite Inferior: {li:.6f}"
        )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Ingrese valores válidos."
        )

# ==========================
# Calcular Límite Superior
# ==========================
def calcular_ls():

    if varianza is None:
        messagebox.showerror(
            "Error",
            "Primero calcule la varianza."
        )
        return

    try:
        alpha = float(entrada_alpha.get())
        n = int(entrada_n.get())

        gl = n - 1

        # Fórmula mostrada por tu profesor
        ls = chi2.ppf(alpha / 2, gl) / (12 * gl)

        lbl_ls.config(
            text=f"Límite Superior: {ls:.6f}"
        )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Ingrese valores válidos."
        )

# ==========================
# Ventana
# ==========================

ventana = tk.Tk()
ventana.title("Prueba de Varianza")
ventana.geometry("650x520")

# RN
tk.Label(
    ventana,
    text="RN (separados por espacios)"
).pack()

entrada_rn = tk.Entry(
    ventana,
    width=70
)
entrada_rn.pack()

# Media
tk.Label(
    ventana,
    text="Media muestral"
).pack()

entrada_media = tk.Entry(
    ventana
)
entrada_media.pack()

# n
tk.Label(
    ventana,
    text="Tamaño de muestra (n)"
).pack()

entrada_n = tk.Entry(
    ventana
)
entrada_n.pack()

# Alpha
tk.Label(
    ventana,
    text="Nivel de significancia (α)"
).pack()

entrada_alpha = tk.Entry(
    ventana
)
entrada_alpha.pack()

# Botón Varianza
tk.Button(
    ventana,
    text="Calcular Varianza Muestral",
    command=calcular_varianza
).pack(pady=10)

lbl_varianza = tk.Label(
    ventana,
    text="Varianza muestral:"
)
lbl_varianza.pack()

# Botón LI
tk.Button(
    ventana,
    text="Calcular Límite Inferior",
    command=calcular_li
).pack(pady=10)

lbl_li = tk.Label(
    ventana,
    text="Límite Inferior:"
)
lbl_li.pack()

# Botón LS
tk.Button(
    ventana,
    text="Calcular Límite Superior",
    command=calcular_ls
).pack(pady=10)

lbl_ls = tk.Label(
    ventana,
    text="Límite Superior:"
)
lbl_ls.pack()

ventana.mainloop()