import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(-2, 2, 5)
y = np.linspace(-2, 2, 5)
z = np.linspace(-2, 2, 5)
X, Y, Z = np.meshgrid(x, y, z)

f = 2*X+Y+Z**4

fx = 2
fy = Z**2
fz = 3*Y*Z**3

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

ax.quiver(X, Y, Z, fx, fy, fz, length=0.2, normalize=True, color='red')

plt.show()