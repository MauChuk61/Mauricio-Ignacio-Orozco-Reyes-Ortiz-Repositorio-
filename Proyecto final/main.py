import tkinter as tk
import subprocess
import sys

def abrir(archivo):
    subprocess.Popen([sys.executable, archivo])

# ==========================
# VENTANA PRINCIPAL
# ==========================
ventana = tk.Tk()
ventana.title("Generadores de Números Pseudoaleatorios")
ventana.geometry("550x650")

# ==========================
# SCROLL
# ==========================
canvas = tk.Canvas(ventana)
scrollbar = tk.Scrollbar(ventana, orient="vertical", command=canvas.yview)
frame = tk.Frame(canvas)

frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# ==========================
# TÍTULO
# ==========================
tk.Label(
    frame,
    text="Bienvenido a la calculadora de simulación\nSeleccione un algoritmo",
    font=("Arial", 16, "bold"),
    justify="center"
).pack(pady=20)

# ==========================
# BOTONES
# ==========================
botones = [
    ("Cuadrados Medios", "Algoritmos_Cuadrados_Medios.py"),
    ("Congruencial Lineal", "Algoritmo_Congruencial_Lineal.py"),
    ("Congruencial Multiplicativo", "Algoritmo_Congruencial_Multiplicativo.py"),
    ("Multiplicador Constante", "multiplicador_constante.py"),
    ("Productos Medios", "productos_medios.py"),
    ("Cálculo de Límites", "Calculo_Límites.py"),
    ("Prueba de Varianza", "Prueba_de_varianza.py"),
    ("Chi Cuadrada", "Chi_cuadrada.py"),
    ("Distribuciones Continuas Uniforme", "Distribuciones_Continuas/Uniforme.py"),
    ("Distribuciones Continuas K-Erlang", "Distribuciones_Continuas/K-Erlang.py"),
    ("Distribuciones Continuas Exponencial", "Distribuciones_Continuas/exponencial.py"),
    ("Distribuciones Continuas Gamma", "Distribuciones_Continuas/Gamma.py"),
    ("Distribuciones Continuas Normal", "Distribuciones_Continuas/Normal.py"),
    ("Distribuciones Continuas Weibull", "Distribuciones_Continuas/Weibull.py"),
    ("Ruleta", "Ruleta.py"),
    ("Lotka Volterra", "Lotka-Volterra.py"),
    ("Simulación COVID-19", "Simulación_COVID.py")
]

for texto, archivo in botones:
    tk.Button(
        frame,
        text=texto,
        width=35,
        command=lambda a=archivo: abrir(a)
    ).pack(pady=5)

# ==========================
# BOTÓN SALIR
# ==========================
tk.Button(
    frame,
    text="Salir",
    width=35,
    command=ventana.destroy
).pack(pady=20)

# ==========================
# SCROLL CON RUEDA DEL MOUSE
# ==========================
def rueda(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

canvas.bind_all("<MouseWheel>", rueda)

ventana.mainloop()