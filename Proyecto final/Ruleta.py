import tkinter as tk
from tkinter import messagebox
import random
import time

class RuletaCasino:
    def __init__(self, root):
        self.root = root
        self.root.title("🎰 Ruleta de Casino 🎰")
        self.root.geometry("1000x800")
        self.root.configure(bg="#1a472a")
        
        # Variables del juego
        self.saldo = 1000
        self.apuesta_actual = 0
        self.tipo_apuesta = "numero"
        self.valor_apuesta = None
        self.historial = []
        self.numero_ganador = None
        
        # Colores de la ruleta
        self.colores = {
            'rojo': ['1','3','5','7','9','12','14','16','18','19','21','23','25','27','30','32','34','36'],
            'negro': ['2','4','6','8','10','11','13','15','17','20','22','24','26','28','29','31','33','35'],
            'verde': ['0']
        }
        
        self.crear_interfaz()
        
    def crear_interfaz(self):
        # Frame principal dividido en dos columnas
        frame_principal = tk.Frame(self.root, bg="#1a472a")
        frame_principal.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Columna izquierda: Ruleta y controles
        frame_izquierda = tk.Frame(frame_principal, bg="#1a472a")
        frame_izquierda.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Columna derecha: Mesa de apuestas
        frame_derecha = tk.Frame(frame_principal, bg="#1a472a")
        frame_derecha.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # --- ZONA DE LA RULETA ---
        self.frame_ruleta = tk.Frame(frame_izquierda, bg="#1a472a")
        self.frame_ruleta.pack(pady=10)
        
        # Canvas para la ruleta
        self.canvas = tk.Canvas(self.frame_ruleta, width=300, height=300, bg="#1a472a", highlightthickness=0)
        self.canvas.pack()
        
        # Dibujar la ruleta
        self.dibujar_ruleta()
        
        # Indicador de número ganador
        self.label_ganador = tk.Label(frame_izquierda, text="🎯 Esperando giro...", 
                                     font=("Arial", 18, "bold"), bg="#1a472a", fg="white")
        self.label_ganador.pack(pady=10)
        
        # --- CONTROLES ---
        frame_controles = tk.Frame(frame_izquierda, bg="#1a472a")
        frame_controles.pack(pady=10)
        
        # Saldo
        self.label_saldo = tk.Label(frame_controles, text=f"💰 Saldo: ${self.saldo}", 
                                   font=("Arial", 16, "bold"), bg="#1a472a", fg="#ffd700")
        self.label_saldo.pack(pady=5)
        
        # Frame para apuesta
        frame_apuesta = tk.Frame(frame_controles, bg="#1a472a")
        frame_apuesta.pack(pady=5)
        
        tk.Label(frame_apuesta, text="Monto a apostar: $", font=("Arial", 12), 
                bg="#1a472a", fg="white").pack(side=tk.LEFT)
        
        self.entry_apuesta = tk.Entry(frame_apuesta, width=10, font=("Arial", 12))
        self.entry_apuesta.pack(side=tk.LEFT, padx=5)
        
        # Botones de acción
        frame_botones_accion = tk.Frame(frame_controles, bg="#1a472a")
        frame_botones_accion.pack(pady=10)
        
        self.btn_girar = tk.Button(frame_botones_accion, text="🎰 GIRAR", 
                                  command=self.girar_ruleta, font=("Arial", 14, "bold"),
                                  bg="#ff6b35", fg="white", padx=20, pady=10, width=15)
        self.btn_girar.pack(side=tk.LEFT, padx=5)
        
        self.btn_limpiar = tk.Button(frame_botones_accion, text="🗑️ Limpiar", 
                                     command=self.limpiar_apuestas, font=("Arial", 12),
                                     bg="#666", fg="white", padx=15, pady=10)
        self.btn_limpiar.pack(side=tk.LEFT, padx=5)
        
        # --- MESA DE APUESTAS ---
        self.frame_mesa = tk.Frame(frame_derecha, bg="#0d2818", padx=10, pady=10, relief=tk.RAISED, bd=3)
        self.frame_mesa.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(self.frame_mesa, text="🟢 MESA DE APUESTAS", font=("Arial", 14, "bold"),
                bg="#0d2818", fg="#ffd700").pack(pady=5)
        
        # Apuestas por números
        frame_numeros = tk.Frame(self.frame_mesa, bg="#0d2818")
        frame_numeros.pack(pady=5)
        
        tk.Label(frame_numeros, text="Apuesta por Número:", font=("Arial", 10, "bold"),
                bg="#0d2818", fg="white").pack()
        
        frame_botones_numeros = tk.Frame(frame_numeros, bg="#0d2818")
        frame_botones_numeros.pack(pady=5)
        
        # Botones de números 0-36 organizados en filas
        for i in range(0, 37, 3):
            row = tk.Frame(frame_botones_numeros, bg="#0d2818")
            row.pack()
            for j in range(3):
                num = i + j
                if num <= 36:
                    color = self.get_color_numero(str(num))
                    btn = tk.Button(row, text=str(num), width=3, height=1,
                                  command=lambda n=num: self.seleccionar_numero(n),
                                  bg=color, fg="white" if color in ['red', 'black', 'green'] else "black",
                                  font=("Arial", 10, "bold"))
                    btn.pack(side=tk.LEFT, padx=1, pady=1)
        
        # Apuestas especiales
        frame_especiales = tk.Frame(self.frame_mesa, bg="#0d2818")
        frame_especiales.pack(pady=10)
        
        tk.Label(frame_especiales, text="Apuestas Especiales:", font=("Arial", 10, "bold"),
                bg="#0d2818", fg="white").pack()
        
        frame_botones_especiales = tk.Frame(frame_especiales, bg="#0d2818")
        frame_botones_especiales.pack(pady=5)
        
        # Fila 1: Par/Impar, Rojo/Negro
        frame_row1 = tk.Frame(frame_botones_especiales, bg="#0d2818")
        frame_row1.pack(pady=2)
        
        tk.Button(frame_row1, text="🔴 Rojo", command=lambda: self.apuesta_especial("rojo"),
                 bg="red", fg="white", font=("Arial", 10, "bold"), width=8).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_row1, text="⚫ Negro", command=lambda: self.apuesta_especial("negro"),
                 bg="black", fg="white", font=("Arial", 10, "bold"), width=8).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_row1, text="🔢 Par", command=lambda: self.apuesta_especial("par"),
                 bg="#4a4a4a", fg="white", font=("Arial", 10, "bold"), width=8).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_row1, text="🔢 Impar", command=lambda: self.apuesta_especial("impar"),
                 bg="#4a4a4a", fg="white", font=("Arial", 10, "bold"), width=8).pack(side=tk.LEFT, padx=2)
        
        # Fila 2: Docenas
        frame_row2 = tk.Frame(frame_botones_especiales, bg="#0d2818")
        frame_row2.pack(pady=2)
        
        tk.Button(frame_row2, text="1ra Docena (1-12)", command=lambda: self.apuesta_especial("docena1"),
                 bg="#2196F3", fg="white", font=("Arial", 9, "bold"), width=12).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_row2, text="2da Docena (13-24)", command=lambda: self.apuesta_especial("docena2"),
                 bg="#4CAF50", fg="white", font=("Arial", 9, "bold"), width=12).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_row2, text="3ra Docena (25-36)", command=lambda: self.apuesta_especial("docena3"),
                 bg="#FF9800", fg="white", font=("Arial", 9, "bold"), width=12).pack(side=tk.LEFT, padx=2)
        
        # Fila 3: Columnas
        frame_row3 = tk.Frame(frame_botones_especiales, bg="#0d2818")
        frame_row3.pack(pady=2)
        
        tk.Button(frame_row3, text="Columna 1", command=lambda: self.apuesta_especial("col1"),
                 bg="#9C27B0", fg="white", font=("Arial", 9, "bold"), width=10).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_row3, text="Columna 2", command=lambda: self.apuesta_especial("col2"),
                 bg="#3F51B5", fg="white", font=("Arial", 9, "bold"), width=10).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_row3, text="Columna 3", command=lambda: self.apuesta_especial("col3"),
                 bg="#E91E63", fg="white", font=("Arial", 9, "bold"), width=10).pack(side=tk.LEFT, padx=2)
        
        # Fila 4: Rangos
        frame_row4 = tk.Frame(frame_botones_especiales, bg="#0d2818")
        frame_row4.pack(pady=2)
        
        tk.Button(frame_row4, text="1-18", command=lambda: self.apuesta_especial("bajo"),
                 bg="#795548", fg="white", font=("Arial", 9, "bold"), width=10).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_row4, text="19-36", command=lambda: self.apuesta_especial("alto"),
                 bg="#607D8B", fg="white", font=("Arial", 9, "bold"), width=10).pack(side=tk.LEFT, padx=2)
        
        # Historial
        frame_historial = tk.Frame(frame_derecha, bg="#1a472a")
        frame_historial.pack(pady=10, fill=tk.X)
        
        tk.Label(frame_historial, text="📊 Historial:", font=("Arial", 12, "bold"),
                bg="#1a472a", fg="white").pack()
        
        self.listbox_historial = tk.Listbox(frame_historial, height=4, font=("Arial", 10))
        self.listbox_historial.pack(fill=tk.X, padx=10)
        
    def get_color_numero(self, num):
        if num in self.colores['rojo']:
            return 'red'
        elif num in self.colores['negro']:
            return 'black'
        else:
            return 'green'
    
    def dibujar_ruleta(self):
        self.canvas.delete("all")
        centro_x, centro_y = 150, 150
        radio = 140
        
        # Dibujar números en la ruleta
        angulos = [i * (360/37) for i in range(37)]
        numeros = ['0'] + [str(i) for i in range(1, 37)]
        
        for i, num in enumerate(numeros):
            angulo = angulos[i]
            x = centro_x + radio * 0.85 * np.cos(np.radians(angulo - 90))
            y = centro_y + radio * 0.85 * np.sin(np.radians(angulo - 90))
            
            color = self.get_color_numero(num)
            self.canvas.create_oval(x-15, y-15, x+15, y+15, fill=color, outline='white', width=2)
            self.canvas.create_text(x, y, text=num, fill='white' if color in ['red', 'black', 'green'] else 'black',
                                   font=("Arial", 8, "bold"))
        
        # Círculo central
        self.canvas.create_oval(centro_x-30, centro_y-30, centro_x+30, centro_y+30, 
                               fill='gold', outline='white', width=3)
        self.canvas.create_text(centro_x, centro_y, text="🎯", font=("Arial", 20))
        
        # Borde de la ruleta
        self.canvas.create_oval(centro_x-radio, centro_y-radio, centro_x+radio, centro_y+radio,
                               outline='#ffd700', width=5)
        self.canvas.create_oval(centro_x-radio-10, centro_y-radio-10, centro_x+radio+10, centro_y+radio+10,
                               outline='white', width=2)
    
    def seleccionar_numero(self, num):
        self.tipo_apuesta = "numero"
        self.valor_apuesta = num
        self.label_ganador.config(text=f"🎯 Apostando al número {num}", fg="#ffd700")
        self.resaltar_numero(num)
    
    def resaltar_numero(self, num):
        # Limpiar resaltados anteriores
        for widget in self.frame_mesa.winfo_children():
            if isinstance(widget, tk.Frame):
                for child in widget.winfo_children():
                    if isinstance(child, tk.Frame):
                        for btn in child.winfo_children():
                            if isinstance(btn, tk.Button):
                                btn.config(bg=self.get_color_numero(btn.cget('text')) if btn.cget('text') != '' else 'gray')
        
        # Resaltar el número seleccionado
        for widget in self.frame_mesa.winfo_children():
            if isinstance(widget, tk.Frame):
                for child in widget.winfo_children():
                    if isinstance(child, tk.Frame):
                        for btn in child.winfo_children():
                            if isinstance(btn, tk.Button) and btn.cget('text') == str(num):
                                btn.config(bg='yellow')
    
    def apuesta_especial(self, tipo):
        self.tipo_apuesta = tipo
        nombres = {
            'rojo': 'Rojo', 'negro': 'Negro', 'par': 'Par', 'impar': 'Impar',
            'docena1': '1ra Docena', 'docena2': '2da Docena', 'docena3': '3ra Docena',
            'col1': 'Columna 1', 'col2': 'Columna 2', 'col3': 'Columna 3',
            'bajo': '1-18', 'alto': '19-36'
        }
        self.valor_apuesta = tipo
        self.label_ganador.config(text=f"🎯 Apostando a: {nombres.get(tipo, tipo)}", fg="#ffd700")
    
    def girar_ruleta(self):
        try:
            monto = float(self.entry_apuesta.get())
            if monto <= 0:
                messagebox.showerror("Error", "El monto debe ser mayor a 0")
                return
            if monto > self.saldo:
                messagebox.showerror("Error", "Saldo insuficiente")
                return
            if self.valor_apuesta is None:
                messagebox.showerror("Error", "Seleccione una apuesta")
                return
            
            self.apuesta_actual = monto
            self.btn_girar.config(state=tk.DISABLED)
            self.label_ganador.config(text="🎰 GIRANDO...", fg="#ff6b35")
            
            # Simular giro con animación
            self.root.update()
            time.sleep(0.5)
            
            # Generar número ganador
            self.numero_ganador = random.randint(0, 36)
            resultado = self.calcular_ganancia()
            
            # Actualizar saldo
            self.saldo += resultado
            self.label_saldo.config(text=f"💰 Saldo: ${self.saldo:.2f}")
            
            # Mostrar resultado
            color = self.get_color_numero(str(self.numero_ganador))
            mensaje = f"🎯 Número: {self.numero_ganador} ({color.upper()})"
            if resultado > 0:
                mensaje += f"\n✅ Ganaste ${resultado:.2f}!"
            else:
                mensaje += f"\n❌ Perdiste ${self.apuesta_actual:.2f}"
            
            self.label_ganador.config(text=mensaje, fg="#ffd700" if resultado > 0 else "#ff6b35")
            
            # Registrar en historial
            self.historial.append(self.numero_ganador)
            self.listbox_historial.insert(0, f"{len(self.historial)}: {self.numero_ganador}")
            if len(self.historial) > 50:
                self.historial.pop()
                self.listbox_historial.delete(50)
            
            # Resetear
            self.valor_apuesta = None
            self.btn_girar.config(state=tk.NORMAL)
            
            # Verificar si el saldo llegó a 0
            if self.saldo <= 0:
                messagebox.showinfo("Game Over", "💀 Te quedaste sin saldo!\nReinicia el juego.")
                self.saldo = 1000
                self.label_saldo.config(text=f"💰 Saldo: ${self.saldo}")
            
        except ValueError:
            messagebox.showerror("Error", "Ingrese un monto válido")
    
    def calcular_ganancia(self):
        ganancia = -self.apuesta_actual
        num_str = str(self.numero_ganador)
        
        if self.tipo_apuesta == "numero":
            if self.valor_apuesta == self.numero_ganador:
                ganancia = self.apuesta_actual * 35
        elif self.tipo_apuesta == "rojo":
            if num_str in self.colores['rojo']:
                ganancia = self.apuesta_actual * 2
        elif self.tipo_apuesta == "negro":
            if num_str in self.colores['negro']:
                ganancia = self.apuesta_actual * 2
        elif self.tipo_apuesta == "par":
            if self.numero_ganador % 2 == 0 and self.numero_ganador != 0:
                ganancia = self.apuesta_actual * 2
        elif self.tipo_apuesta == "impar":
            if self.numero_ganador % 2 != 0:
                ganancia = self.apuesta_actual * 2
        elif self.tipo_apuesta == "docena1":
            if 1 <= self.numero_ganador <= 12:
                ganancia = self.apuesta_actual * 3
        elif self.tipo_apuesta == "docena2":
            if 13 <= self.numero_ganador <= 24:
                ganancia = self.apuesta_actual * 3
        elif self.tipo_apuesta == "docena3":
            if 25 <= self.numero_ganador <= 36:
                ganancia = self.apuesta_actual * 3
        elif self.tipo_apuesta == "col1":
            if self.numero_ganador % 3 == 1 and self.numero_ganador != 0:
                ganancia = self.apuesta_actual * 3
        elif self.tipo_apuesta == "col2":
            if self.numero_ganador % 3 == 2 and self.numero_ganador != 0:
                ganancia = self.apuesta_actual * 3
        elif self.tipo_apuesta == "col3":
            if self.numero_ganador % 3 == 0 and self.numero_ganador != 0:
                ganancia = self.apuesta_actual * 3
        elif self.tipo_apuesta == "bajo":
            if 1 <= self.numero_ganador <= 18:
                ganancia = self.apuesta_actual * 2
        elif self.tipo_apuesta == "alto":
            if 19 <= self.numero_ganador <= 36:
                ganancia = self.apuesta_actual * 2
        
        return ganancia
    
    def limpiar_apuestas(self):
        self.valor_apuesta = None
        self.tipo_apuesta = "numero"
        self.label_ganador.config(text="🎯 Esperando giro...", fg="white")
        self.entry_apuesta.delete(0, tk.END)
        
        # Limpiar resaltados
        for widget in self.frame_mesa.winfo_children():
            if isinstance(widget, tk.Frame):
                for child in widget.winfo_children():
                    if isinstance(child, tk.Frame):
                        for btn in child.winfo_children():
                            if isinstance(btn, tk.Button):
                                color = self.get_color_numero(btn.cget('text')) if btn.cget('text') not in ['', '🎰 GIRAR', '🗑️ Limpiar'] else 'gray'
                                btn.config(bg=color)

if __name__ == "__main__":
    root = tk.Tk()
    import numpy as np
    juego = RuletaCasino(root)
    root.mainloop()