import numpy as np
import pyvista as pv

# Cria uma grade de pontos
x = np.linspace(-2, 2, 8)
y = np.linspace(-2, 2, 8)
z = np.linspace(-2, 2, 8)
X, Y, Z = np.meshgrid(x, y, z, indexing='ij')

# Define o campo vetorial
U = Y
V = Z
W = X

# Calcula numericamente o rotacional
dV_dz, dV_dy, dV_dx = np.gradient(V, z, y, x, edge_order=2)
dW_dz, dW_dy, dW_dx = np.gradient(W, z, y, x, edge_order=2)
dU_dz, dU_dy, dU_dx = np.gradient(U, z, y, x, edge_order=2)

curl_x = dW_dy - dV_dz
curl_y = dU_dz - dW_dx
curl_z = dV_dx - dU_dy

# Monta a malha para visualização
grid = pv.StructuredGrid(X, Y, Z)
grid["curl_x"] = curl_x.ravel(order="F")
grid["curl_y"] = curl_y.ravel(order="F")
grid["curl_z"] = curl_z.ravel(order="F")
grid["curl"] = np.stack((curl_x.ravel(order="F"), 
                         curl_y.ravel(order="F"), 
                         curl_z.ravel(order="F")), axis=1)

# Visualiza o campo vetorial do rotacional
plotter = pv.Plotter()
plotter.add_arrows(grid.points, grid["curl"], mag=0.5, color="red")
plotter.show_grid()
plotter.add_axes()
plotter.show()
