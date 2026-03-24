import numpy as np
import matplotlib.pyplot as plt

# Cria uma grade de pontos
x = np.linspace(-2, 2, 20)
y = np.linspace(-2, 2, 20)
X, Y = np.meshgrid(x, y)

# Define o campo vetorial
U = -Y  # componente x
V = X   # componente y

# Calcula o rotacional (em 2D é escalar)
# rotacional = dV/dx - dU/dy
dV_dx, dV_dy = np.gradient(V, x, y, edge_order=2)
dU_dx, dU_dy = np.gradient(U, x, y, edge_order=2)
rotacional = dV_dx - dU_dy

# Plotar o campo vetorial
plt.figure(figsize=(8, 6))
plt.quiver(X, Y, U, V, color='blue', scale=20)
plt.title('Campo vetorial F(x, y) = (-y, x)')
plt.xlabel('x')
plt.ylabel('y')
plt.grid()

# Plotar o rotacional como contorno
plt.contourf(X, Y, rotacional, cmap='RdBu', alpha=0.5)
plt.colorbar(label='Rotacional (escala)')
plt.show()
