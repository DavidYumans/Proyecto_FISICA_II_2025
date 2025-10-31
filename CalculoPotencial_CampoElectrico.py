import numpy as np
import matplotlib.pyplot as plt

# ------------------------------
# SISTEMA DE CÁLCULO DE CAMPO Y POTENCIAL ELÉCTRICO
# ------------------------------

k = 8.9875517923e9  # Constante de Coulomb (N·m²/C²)

print("==========================================")
print("  SISTEMA DE CÁLCULO DE CAMPO Y POTENCIAL ")
print("==========================================\n")

# Ingreso de datos por el usuario
n = int(input("¿Cuántas cargas deseas ingresar?: "))

cargas = []
for i in range(n):
    print(f"\nCarga #{i+1}")
    x = float(input("Ingrese posición x (en metros): "))
    y = float(input("Ingrese posición y (en metros): "))
    q_micro = float(input("Ingrese el valor de la carga (en microCoulombs): "))
    q = q_micro * 1e-6  # convertir a Coulombs
    cargas.append((x, y, q))

# Crear la malla de puntos
x, y = np.meshgrid(np.linspace(-0.3, 0.3, 80), np.linspace(-0.3, 0.3, 80))
Ex, Ey, V = np.zeros_like(x), np.zeros_like(y), np.zeros_like(x)

# Calcular campo y potencial en cada punto de la malla
for (xq, yq, q) in cargas:
    rx = x - xq
    ry = y - yq
    r = np.sqrt(rx**2 + ry**2)
    r[r == 0] = np.nan  # Evitar divisiones por cero

    Ex += k * q * rx / r**3
    Ey += k * q * ry / r**3
    V += k * q / r

# ------------------------------
# GRÁFICOS
# ------------------------------

plt.figure(figsize=(7, 7))
plt.title("Campo y Potencial Eléctrico por Varias Cargas Puntuales")

# Líneas de flujo (campo)
plt.streamplot(x, y, Ex, Ey, color='blue', density=1.2, linewidth=0.8, arrowsize=1)

# Contornos del potencial
contornos = plt.contour(x, y, V, levels=20, cmap='plasma')
plt.clabel(contornos, inline=True, fontsize=8)

# Dibujar las cargas
for (xq, yq, q) in cargas:
    color = 'red' if q > 0 else 'black'
    plt.scatter(xq, yq, color=color, s=80, edgecolors='white')
    plt.text(xq + 0.01, yq + 0.01, f"{q*1e6:.1f} µC", color=color)

plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.axis("equal")
plt.grid(True)
plt.show()
