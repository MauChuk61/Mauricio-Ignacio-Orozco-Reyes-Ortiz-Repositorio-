import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button, Slider
import matplotlib.colors as mcolors
from matplotlib.patches import Rectangle
import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure
import threading
import time

class EpidemicSimulationGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Simulación de Propagación Epidémica - COVID-19")
        self.root.geometry("1400x800")
        self.root.configure(bg='#2c3e50')
        
        # Parámetros de simulación
        self.grid_size = 60
        self.contagion_prob = 0.28
        self.disease_duration = 10
        self.mortality = 0.02
        self.mobility = 0.015
        self.initial_infected = 5
        self.simulation_speed = 1
        self.running = False
        self.paused = False
        self.day = 0
        
        # Inicializar simulación
        self.init_simulation()
        
        # Crear interfaz
        self.create_widgets()
        
        # Configurar animación
        self.setup_animation()
        
    def init_simulation(self):
        """Inicializar o reiniciar la simulación"""
        self.grid = np.zeros((self.grid_size, self.grid_size), dtype=int)
        self.infection_days = np.zeros((self.grid_size, self.grid_size), dtype=int)
        
        # Infectados iniciales
        infected_positions = np.random.choice(self.grid_size*self.grid_size, 
                                            self.initial_infected, replace=False)
        for pos in infected_positions:
            row = pos // self.grid_size
            col = pos % self.grid_size
            self.grid[row, col] = 1
            self.infection_days[row, col] = 1
        
        # Estadísticas
        self.stats = {
            'susceptibles': self.grid_size*self.grid_size - self.initial_infected,
            'infectados': self.initial_infected,
            'recuperados': 0,
            'fallecidos': 0,
            'historial': {
                'susceptibles': [],
                'infectados': [],
                'recuperados': [],
                'fallecidos': []
            }
        }
        self.day = 0
        self.running = False
        self.paused = False
        
    def get_neighbors(self, row, col):
        """Obtener vecinos (8-vecindad)"""
        neighbors = []
        for i in [-1, 0, 1]:
            for j in [-1, 0, 1]:
                if i == 0 and j == 0:
                    continue
                nr, nc = row + i, col + j
                if 0 <= nr < self.grid_size and 0 <= nc < self.grid_size:
                    neighbors.append((nr, nc))
        return neighbors
    
    def step_simulation(self):
        """Avanzar un día en la simulación"""
        if not self.running or self.paused:
            return
        
        new_grid = self.grid.copy()
        new_infection_days = self.infection_days.copy()
        
        stats = {
            'susceptibles': 0,
            'infectados': 0,
            'recuperados': 0,
            'fallecidos': 0
        }
        
        for row in range(self.grid_size):
            for col in range(self.grid_size):
                state = self.grid[row, col]
                
                # Movilidad
                if np.random.random() < self.mobility and state != 3:
                    neighbors = self.get_neighbors(row, col)
                    if neighbors:
                        nr, nc = neighbors[np.random.randint(len(neighbors))]
                        new_grid[nr, nc] = state
                        new_grid[row, col] = 0
                        if state == 1:
                            new_infection_days[nr, nc] = self.infection_days[row, col]
                            new_infection_days[row, col] = 0
                        continue
                
                if state == 0:  # Susceptible
                    infected_neighbors = 0
                    for nr, nc in self.get_neighbors(row, col):
                        if self.grid[nr, nc] == 1:
                            infected_neighbors += 1
                    
                    if infected_neighbors > 0:
                        prob = 1 - (1 - self.contagion_prob) ** infected_neighbors
                        if np.random.random() < prob:
                            new_grid[row, col] = 1
                            new_infection_days[row, col] = 1
                            stats['infectados'] += 1
                        else:
                            stats['susceptibles'] += 1
                    else:
                        stats['susceptibles'] += 1
                        
                elif state == 1:  # Infectado
                    days_infected = self.infection_days[row, col] + 1
                    new_infection_days[row, col] = days_infected
                    
                    if days_infected >= self.disease_duration:
                        if np.random.random() < self.mortality:
                            new_grid[row, col] = 3
                            stats['fallecidos'] += 1
                        else:
                            new_grid[row, col] = 2
                            stats['recuperados'] += 1
                    else:
                        stats['infectados'] += 1
                        
                elif state == 2:  # Recuperado
                    stats['recuperados'] += 1
                    
                elif state == 3:  # Fallecido
                    stats['fallecidos'] += 1
        
        self.grid = new_grid
        self.infection_days = new_infection_days
        self.day += 1
        
        self.stats['susceptibles'] = stats['susceptibles']
        self.stats['infectados'] = stats['infectados']
        self.stats['recuperados'] = stats['recuperados']
        self.stats['fallecidos'] = stats['fallecidos']
        
        self.stats['historial']['susceptibles'].append(stats['susceptibles'])
        self.stats['historial']['infectados'].append(stats['infectados'])
        self.stats['historial']['recuperados'].append(stats['recuperados'])
        self.stats['historial']['fallecidos'].append(stats['fallecidos'])
        
        # Actualizar interfaz
        self.update_stats()
        self.update_plots()
        
    def create_widgets(self):
        """Crear widgets de la interfaz"""
        # Frame principal
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Panel izquierdo - Controles
        control_frame = ttk.LabelFrame(main_frame, text="CONTROLES", padding=10)
        control_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        # Título
        title_label = tk.Label(control_frame, text="🦠 SIMULACIÓN COVID-19", 
                               font=('Arial', 14, 'bold'), fg='#e74c3c')
        title_label.pack(pady=(0, 15))
        
        # Parámetros
        params_frame = ttk.LabelFrame(control_frame, text="Parámetros", padding=10)
        params_frame.pack(fill=tk.X, pady=5)
        
        # Probabilidad de contagio
        ttk.Label(params_frame, text="Probabilidad de contagio:").pack(anchor=tk.W)
        self.contagion_var = tk.DoubleVar(value=0.28)
        contagion_scale = ttk.Scale(params_frame, from_=0.0, to=1.0, 
                                   variable=self.contagion_var, orient=tk.HORIZONTAL,
                                   command=lambda x: self.update_param('contagion'))
        contagion_scale.pack(fill=tk.X, pady=(0, 10))
        self.contagion_label = ttk.Label(params_frame, text="28%")
        self.contagion_label.pack(anchor=tk.W)
        
        # Duración enfermedad
        ttk.Label(params_frame, text="Duración enfermedad (días):").pack(anchor=tk.W)
        self.duration_var = tk.IntVar(value=10)
        duration_scale = ttk.Scale(params_frame, from_=1, to=30, 
                                  variable=self.duration_var, orient=tk.HORIZONTAL,
                                  command=lambda x: self.update_param('duration'))
        duration_scale.pack(fill=tk.X, pady=(0, 10))
        self.duration_label = ttk.Label(params_frame, text="10 días")
        self.duration_label.pack(anchor=tk.W)
        
        # Mortalidad
        ttk.Label(params_frame, text="Mortalidad (%):").pack(anchor=tk.W)
        self.mortality_var = tk.DoubleVar(value=2.0)
        mortality_scale = ttk.Scale(params_frame, from_=0.0, to=10.0, 
                                   variable=self.mortality_var, orient=tk.HORIZONTAL,
                                   command=lambda x: self.update_param('mortality'))
        mortality_scale.pack(fill=tk.X, pady=(0, 10))
        self.mortality_label = ttk.Label(params_frame, text="2.0%")
        self.mortality_label.pack(anchor=tk.W)
        
        # Movilidad
        ttk.Label(params_frame, text="Movilidad (%):").pack(anchor=tk.W)
        self.mobility_var = tk.DoubleVar(value=1.5)
        mobility_scale = ttk.Scale(params_frame, from_=0.0, to=10.0, 
                                  variable=self.mobility_var, orient=tk.HORIZONTAL,
                                  command=lambda x: self.update_param('mobility'))
        mobility_scale.pack(fill=tk.X, pady=(0, 10))
        self.mobility_label = ttk.Label(params_frame, text="1.5%")
        self.mobility_label.pack(anchor=tk.W)
        
        # Tamaño de grid
        ttk.Label(params_frame, text="Tamaño población:").pack(anchor=tk.W)
        self.grid_var = tk.IntVar(value=60)
        grid_entry = ttk.Entry(params_frame, textvariable=self.grid_var, width=10)
        grid_entry.pack(anchor=tk.W, pady=(0, 10))
        
        # Botones de control
        btn_frame = ttk.Frame(control_frame)
        btn_frame.pack(fill=tk.X, pady=10)
        
        self.start_btn = ttk.Button(btn_frame, text="▶ Iniciar", 
                                   command=self.start_simulation)
        self.start_btn.pack(side=tk.LEFT, padx=5)
        
        self.pause_btn = ttk.Button(btn_frame, text="⏸ Pausa", 
                                   command=self.toggle_pause, state=tk.DISABLED)
        self.pause_btn.pack(side=tk.LEFT, padx=5)
        
        self.reset_btn = ttk.Button(btn_frame, text="⟳ Reiniciar", 
                                   command=self.reset_simulation)
        self.reset_btn.pack(side=tk.LEFT, padx=5)
        
        # Velocidad
        speed_frame = ttk.Frame(control_frame)
        speed_frame.pack(fill=tk.X, pady=10)
        ttk.Label(speed_frame, text="Velocidad:").pack(side=tk.LEFT)
        self.speed_var = tk.StringVar(value="normal")
        speed_combo = ttk.Combobox(speed_frame, textvariable=self.speed_var,
                                  values=["lenta", "normal", "rápida"],
                                  state="readonly", width=10)
        speed_combo.pack(side=tk.LEFT, padx=5)
        speed_combo.bind('<<ComboboxSelected>>', self.update_speed)
        
        # Estadísticas
        stats_frame = ttk.LabelFrame(control_frame, text="Estadísticas", padding=10)
        stats_frame.pack(fill=tk.X, pady=10)
        
        self.stats_text = tk.Text(stats_frame, height=8, width=25, 
                                 font=('Courier', 10))
        self.stats_text.pack(fill=tk.BOTH, expand=True)
        
        # Panel derecho - Gráficos
        plot_frame = ttk.Frame(main_frame)
        plot_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Crear figura con dos subplots
        self.fig = Figure(figsize=(10, 7), dpi=100)
        self.fig.patch.set_facecolor('#ecf0f1')
        
        # Subplot 1: Grid de población
        self.ax1 = self.fig.add_subplot(1, 2, 1)
        self.ax1.set_title('Estado de la Población', fontsize=12, fontweight='bold')
        
        # Subplot 2: Evolución
        self.ax2 = self.fig.add_subplot(1, 2, 2)
        self.ax2.set_title('Evolución de la Epidemia', fontsize=12, fontweight='bold')
        self.ax2.set_xlabel('Días')
        self.ax2.set_ylabel('Población')
        self.ax2.grid(True, alpha=0.3)
        
        # Colores para estados
        self.colors = ['#2ecc71', '#e74c3c', '#3498db', '#95a5a6']
        self.cmap = mcolors.ListedColormap(self.colors)
        self.bounds = [0, 1, 2, 3, 4]
        self.norm = mcolors.BoundaryNorm(self.bounds, self.cmap.N)
        
        # Mostrar grid inicial
        self.grid_display = self.ax1.imshow(self.grid, cmap=self.cmap, 
                                           norm=self.norm, interpolation='nearest')
        self.ax1.set_xticks([])
        self.ax1.set_yticks([])
        
        # Líneas de evolución
        self.line_s = self.ax2.plot([], [], 'g-', label='Susceptibles', linewidth=2)[0]
        self.line_i = self.ax2.plot([], [], 'r-', label='Infectados', linewidth=2)[0]
        self.line_r = self.ax2.plot([], [], 'b-', label='Recuperados', linewidth=2)[0]
        self.line_d = self.ax2.plot([], [], 'k-', label='Fallecidos', linewidth=2)[0]
        self.ax2.legend(loc='upper right')
        
        # Leyenda para el grid
        legend_elements = [
            Rectangle((0,0),1,1, facecolor='#2ecc71', label='Susceptibles'),
            Rectangle((0,0),1,1, facecolor='#e74c3c', label='Infectados'),
            Rectangle((0,0),1,1, facecolor='#3498db', label='Recuperados'),
            Rectangle((0,0),1,1, facecolor='#95a5a6', label='Fallecidos')
        ]
        self.ax1.legend(handles=legend_elements, loc='upper right', fontsize=8)
        
        # Canvas para matplotlib
        self.canvas = FigureCanvasTkAgg(self.fig, plot_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Toolbar
        toolbar = NavigationToolbar2Tk(self.canvas, plot_frame)
        toolbar.update()
        
        # Actualizar estadísticas iniciales
        self.update_stats()
        
    def update_param(self, param):
        """Actualizar parámetros desde los sliders"""
        if param == 'contagion':
            val = self.contagion_var.get()
            self.contagion_label.config(text=f"{val*100:.0f}%")
            self.contagion_prob = val
        elif param == 'duration':
            val = int(self.duration_var.get())
            self.duration_label.config(text=f"{val} días")
            self.disease_duration = val
        elif param == 'mortality':
            val = self.mortality_var.get()
            self.mortality_label.config(text=f"{val:.1f}%")
            self.mortality = val / 100
        elif param == 'mobility':
            val = self.mobility_var.get()
            self.mobility_label.config(text=f"{val:.1f}%")
            self.mobility = val / 100
            
    def update_speed(self, event=None):
        """Actualizar velocidad de simulación"""
        speed_map = {"lenta": 3, "normal": 1, "rápida": 0.3}
        self.simulation_speed = speed_map.get(self.speed_var.get(), 1)
        
    def update_stats(self):
        """Actualizar texto de estadísticas"""
        stats_text = f"""
📊 DÍA: {self.day}
━━━━━━━━━━━━━━━━━━━
🟢 Susceptibles: {self.stats['susceptibles']}
🔴 Infectados: {self.stats['infectados']}
🔵 Recuperados: {self.stats['recuperados']}
⚫ Fallecidos: {self.stats['fallecidos']}
━━━━━━━━━━━━━━━━━━━
📈 Total: {self.grid_size*self.grid_size}
        """
        self.stats_text.delete(1.0, tk.END)
        self.stats_text.insert(1.0, stats_text)
        
    def update_plots(self):
        """Actualizar gráficos"""
        # Actualizar grid
        self.grid_display.set_array(self.grid)
        
        # Actualizar evolución
        days = range(len(self.stats['historial']['susceptibles']))
        self.line_s.set_data(days, self.stats['historial']['susceptibles'])
        self.line_i.set_data(days, self.stats['historial']['infectados'])
        self.line_r.set_data(days, self.stats['historial']['recuperados'])
        self.line_d.set_data(days, self.stats['historial']['fallecidos'])
        
        # Ajustar límites
        if self.stats['historial']['susceptibles']:
            self.ax2.set_xlim(0, max(10, len(self.stats['historial']['susceptibles'])))
            max_val = max([
                max(self.stats['historial']['susceptibles'] or [0]),
                max(self.stats['historial']['infectados'] or [0]),
                max(self.stats['historial']['recuperados'] or [0]),
                max(self.stats['historial']['fallecidos'] or [0])
            ])
            self.ax2.set_ylim(0, max_val * 1.1 if max_val > 0 else 10)
        
        self.canvas.draw_idle()
        
    def simulation_loop(self):
        """Bucle principal de simulación"""
        while self.running:
            if not self.paused:
                self.step_simulation()
                time.sleep(0.1 * self.simulation_speed)
            else:
                time.sleep(0.1)
                
            # Verificar si la epidemia terminó
            if self.stats['infectados'] == 0 and self.day > 0:
                self.running = False
                self.pause_btn.config(state=tk.DISABLED)
                self.start_btn.config(text="▶ Iniciar")
                messagebox.showinfo("Simulación Completa", 
                                   f"La epidemia ha terminado en {self.day} días.\n"
                                   f"Total fallecidos: {self.stats['fallecidos']}")
                break
                
    def start_simulation(self):
        """Iniciar simulación"""
        if not self.running:
            # Verificar si hay infectados
            if np.sum(self.grid == 1) == 0:
                messagebox.showwarning("Advertencia", 
                                      "No hay infectados. Reinicie la simulación.")
                return
                
            # Actualizar tamaño de grid si cambió
            new_size = self.grid_var.get()
            if new_size != self.grid_size:
                self.grid_size = new_size
                self.init_simulation()
                
            self.running = True
            self.paused = False
            self.start_btn.config(text="⏳ Ejecutando...", state=tk.DISABLED)
            self.pause_btn.config(state=tk.NORMAL, text="⏸ Pausa")
            self.reset_btn.config(state=tk.DISABLED)
            
            # Iniciar bucle en hilo separado
            threading.Thread(target=self.simulation_loop, daemon=True).start()
            
    def toggle_pause(self):
        """Pausar/Reanudar simulación"""
        self.paused = not self.paused
        self.pause_btn.config(text="▶ Reanudar" if self.paused else "⏸ Pausa")
        
    def reset_simulation(self):
        """Reiniciar simulación"""
        self.running = False
        self.paused = False
        self.init_simulation()
        self.start_btn.config(text="▶ Iniciar", state=tk.NORMAL)
        self.pause_btn.config(text="⏸ Pausa", state=tk.DISABLED)
        self.reset_btn.config(state=tk.NORMAL)
        self.update_stats()
        self.update_plots()
        
    def setup_animation(self):
        """Configurar animación inicial"""
        self.update_stats()
        self.update_plots()
        
    def run(self):
        """Iniciar aplicación"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()
        
    def on_closing(self):
        """Manejar cierre de la aplicación"""
        self.running = False
        self.root.destroy()

# Ejecutar aplicación
if __name__ == "__main__":
    app = EpidemicSimulationGUI()
    app.run()