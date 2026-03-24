import numpy as np
import matplotlib.pyplot as plt
import math as mt

# Defina a grade de pontos
x = np.linspace(-100, 100, 20)
y = np.linspace(-100, 100, 20)
X, Y = np.meshgrid(x, y)

# Defina a função
Z = X**2 + Y**2

# Calcule as derivadas parciais (gradiente)
#fx = Y/2*(X**2 + Y**2)
#fy = -X/2*(X**2 + Y**2)
fx = 2*X + Y**3
fy = 3*X*Y**2 + 4


# Plote o campo vetorial
plt.figure(figsize=(8, 6))
plt.quiver(X, Y, fx, fy, color='red')  # Gradiente (vetor)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Gradiente de f(x, y) = x² + y²')
plt.grid(True)
plt.show()
