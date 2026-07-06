import tkinter as tk
from tkinter import messagebox


def congruencial_multiplicativo():
    try:
        # Leer datos
        a = int(entrada_a.get())
        m = int(entrada_m.get())
        x0 = int(entrada_x0.get())
        n = int(entrada_n.get())

        # Validaciones
        if a <= 0:
            messagebox.showerror("Error", "El multiplicador (a) debe ser mayor que 0.")
            return

        if m <= 1:
            messagebox.showerror("Error", "El módulo (m) debe ser mayor que 1.")
            return

        if x0 <= 0:
            messagebox.showerror("Error", "La semilla (X0) debe ser mayor que 0.")
            return

        if x0 >= m:
            messagebox.showerror("Error", "La semilla (X0) debe ser menor que el módulo (m).")
            return

        if n <= 0:
            messagebox.showerror("Error", "El número de iteraciones debe ser mayor que 0.")
            return

        # Limpiar salida
        salida.delete("1.0", tk.END)

        # Encabezado
        salida.insert(tk.END, "GENERADOR CONGRUENCIAL MULTIPLICATIVO\n")
        salida.insert(tk.END, "=" * 50 + "\n\n")
        salida.insert(tk.END, f"{'Iteración':<12}{'Xi':<12}{'Ri':<15}\n")
        salida.insert(tk.END, "-" * 40 + "\n")

        xi = x0

        # Generación de números
        for i in range(1, n + 1):
            xi = (a * xi) % m
            ri = xi / (m - 1)

            salida.insert(
                tk.END,
                f"{i:<12}{xi:<12}{ri:.6f}\n"
            )

    except ValueError:
        messagebox.showerror("Error", "Ingrese únicamente números enteros.")


# ============================
# VENTANA PRINCIPAL
# ============================
ventana = tk.Tk()
ventana.title("Algoritmo Congruencial Multiplicativo")
ventana.geometry("550x550")
ventana.resizable(False, False)

# ============================
# TÍTULO
# ============================
tk.Label(
    ventana,
    text="Algoritmo Congruencial Multiplicativo",
    font=("Arial", 14, "bold")
).pack(pady=10)

# ============================
# ENTRADAS
# ============================
frame = tk.Frame(ventana)
frame.pack()

tk.Label(frame, text="Multiplicador (a):", width=22, anchor="w").grid(row=0, column=0, pady=5, padx=5)
entrada_a = tk.Entry(frame, width=20)
entrada_a.grid(row=0, column=1)

tk.Label(frame, text="Módulo (m):", width=22, anchor="w").grid(row=1, column=0, pady=5, padx=5)
entrada_m = tk.Entry(frame, width=20)
entrada_m.grid(row=1, column=1)

tk.Label(frame, text="Semilla (X0):", width=22, anchor="w").grid(row=2, column=0, pady=5, padx=5)
entrada_x0 = tk.Entry(frame, width=20)
entrada_x0.grid(row=2, column=1)

tk.Label(frame, text="Número de iteraciones:", width=22, anchor="w").grid(row=3, column=0, pady=5, padx=5)
entrada_n = tk.Entry(frame, width=20)
entrada_n.grid(row=3, column=1)

# ============================
# BOTÓN
# ============================
tk.Button(
    ventana,
    text="Generar",
    width=20,
    command=congruencial_multiplicativo
).pack(pady=15)

# ============================
# ÁREA DE RESULTADOS
# ============================
salida = tk.Text(
    ventana,
    width=60,
    height=18,
    font=("Courier New", 10)
)
salida.pack(pady=5)

# ============================
# EJECUTAR
# ============================
ventana.mainloop()