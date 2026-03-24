import numpy as np
import matplotlib.pyplot as plt

# Parâmetros da hipérbole
a, b = 1, 1  # x^2 - y^2 = 0 (já normalizada)

# Ângulo de rotação
theta = 0.5 * np.arctan(24 / 7)  # Converte para radianos
cos_t, sin_t = np.cos(theta), np.sin(theta)

# Gerando pontos da hipérbole
t = np.linspace(-2, 2, 400)
x = np.cosh(t)
y = np.sinh(t)

# Rotacionando os pontos
x_rot = x * cos_t - y * sin_t
y_rot = x * sin_t + y * cos_t

# Criando o gráfico
plt.figure(figsize=(6,6))
plt.plot(x_rot, y_rot, 'b', label="Hipérbole (braço 1)")
plt.plot(-x_rot, -y_rot, 'b', label="Hipérbole (braço 2)")
plt.axhline(0, color='gray', linewidth=1)
plt.axvline(0, color='gray', linewidth=1)
plt.xlim(-2, 2)
plt.ylim(-2, 2)
plt.legend()
plt.title("Hipérbole associada à matriz T")
plt.grid()
plt.show()
