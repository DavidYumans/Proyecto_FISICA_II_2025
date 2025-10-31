import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# Funciones de cálculo
# -------------------------------

def calcular_campo_potencial(cargas):
    """Calcula el campo eléctrico y potencial en una cuadrícula 2D."""
    # Definir el espacio de cálculo
    x = np.linspace(-5, 5, 40)
    y = np.linspace(-5, 5, 40)
    X, Y = np.meshgrid(x, y)

    # Inicializar campos
    Ex, Ey, V = np.zeros(X.shape), np.zeros(Y.shape), np.zeros(X.shape)

    k = 9e9  # Constante de Coulomb

    # Sumar contribuciones de cada carga
    for q, posx, posy in cargas:
        dx = X - posx
        dy = Y - posy
        r = np.sqrt(dx**2 + dy**2) + 1e-9  # Evitar división por cero
        Ex += k * q * dx / r**3
        Ey += k * q * dy / r**3
        V += k * q / r

    return X, Y, Ex, Ey, V


def graficar_resultado(cargas):
    """Genera el gráfico del campo y el potencial."""
    X, Y, Ex, Ey, V = calcular_campo_potencial(cargas)

    plt.figure(figsize=(8, 6))
    plt.title("Campo y Potencial Eléctrico (Cargas Puntuales)")
    plt.xlabel("x [m]")
    plt.ylabel("y [m]")

    # Potencial (fondo de color)
    plt.contourf(X, Y, V, levels=50, cmap="plasma", alpha=0.7)
    plt.colorbar(label="Potencial (V)")

    # Líneas de campo eléctrico
    plt.streamplot(X, Y, Ex, Ey, color="white", density=1.2, linewidth=0.7)

    # Dibujar las cargas
    for q, posx, posy in cargas:
        color = 'red' if q > 0 else 'blue'
        plt.scatter(posx, posy, c=color, s=120, edgecolors='black')
        plt.text(posx + 0.2, posy + 0.2, f"{q:+.1e} C", color=color, fontsize=9)

    plt.tight_layout()
    plt.show()


# -------------------------------
# Interfaz gráfica (Tkinter)
# -------------------------------

class VentanaCampoElectric(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Cálculo de Potencial y Campo Eléctrico")
        self.geometry("600x400")
        self.resizable(False, False)

        self.cargas = []
        self.crear_interfaz()

    def crear_interfaz(self):
        # Título
        ttk.Label(self, text="Ingrese los datos de las cargas:", font=("Segoe UI", 12, "bold")).pack(pady=10)

        frame_inputs = ttk.Frame(self)
        frame_inputs.pack(pady=5)

        ttk.Label(frame_inputs, text="Carga (C):").grid(row=0, column=0, padx=5)
        self.entry_q = ttk.Entry(frame_inputs, width=10)
        self.entry_q.grid(row=0, column=1)

        ttk.Label(frame_inputs, text="Posición X:").grid(row=0, column=2, padx=5)
        self.entry_x = ttk.Entry(frame_inputs, width=10)
        self.entry_x.grid(row=0, column=3)

        ttk.Label(frame_inputs, text="Posición Y:").grid(row=0, column=4, padx=5)
        self.entry_y = ttk.Entry(frame_inputs, width=10)
        self.entry_y.grid(row=0, column=5)

        ttk.Button(frame_inputs, text="Agregar Carga", command=self.agregar_carga).grid(row=0, column=6, padx=10)

        # Lista de cargas
        self.lista = tk.Listbox(self, height=8, width=60)
        self.lista.pack(pady=10)

        # Botones principales
        frame_botones = ttk.Frame(self)
        frame_botones.pack(pady=10)

        ttk.Button(frame_botones, text="Calcular y Graficar", command=self.calcular).grid(row=0, column=0, padx=10)
        ttk.Button(frame_botones, text="Limpiar Todo", command=self.limpiar).grid(row=0, column=1, padx=10)

    def agregar_carga(self):
        try:
            q = float(self.entry_q.get())
            x = float(self.entry_x.get())
            y = float(self.entry_y.get())
            self.cargas.append((q, x, y))
            self.lista.insert(tk.END, f"Carga {q:+.2e} C en ({x}, {y})")
            self.entry_q.delete(0, tk.END)
            self.entry_x.delete(0, tk.END)
            self.entry_y.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos.")

    def calcular(self):
        if not self.cargas:
            messagebox.showwarning("Atención", "Debe ingresar al menos una carga.")
            return
        graficar_resultado(self.cargas)

    def limpiar(self):
        self.cargas.clear()
        self.lista.delete(0, tk.END)


# -------------------------------
# Ejecución principal
# -------------------------------
if __name__ == "__main__":
    app = VentanaCampoElectric()
    app.mainloop()
