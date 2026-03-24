import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import axes3d

x1 = np.linspace(0, 25, 5)
y1 = np.linspace(-2, 2, 5)
z1 = np.linspace(0, 5, 5)
X, Y, Z = np.meshgrid(x1, y1, z1)

fx1 = Y+Z
fy1 = X+Z
fz1 = X+Y

fig = plt.figure(figsize=(10, 7))

ax = fig.add_subplot(111, projection='3d')
ax.quiver(X, Y, Z, fx1, fy1, fz1, length=0.3, normalize=True, color='red')


t = np.linspace(0,5,100)

x2 = t**2
y2 = np.sin(t)
z2 = t

dx2 = 2*t
dy2 = np.cos(t)
dz2 = np.ones_like(t)

ax.plot(x2, y2, z2, color='black')

step = 5  # espaçamento entre as setas
ax.quiver(
    x2[::step], y2[::step], z2[::step],  # Ponto inicial de cada seta
    dx2[::step], dy2[::step], dz2[::step],  # Direção de cada seta
    length=0.6, normalize=True, color='black'
)

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')

plt.legend()
plt.show()