import matplotlib.pyplot as plt
import numpy as np

# 1. Set up the figure and 3D axis
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# 2. Create the data meshgrid
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
X, Y = np.meshgrid(x, y)

# A complex function: Rastrigin function-style mixed with a Gaussian
R = np.sqrt(X ** 2 + Y ** 2)
Z = np.sin(R) + 0.1 * X ** 2 + 0.1 * Y ** 2

# 3. Plot the 3D surface
surf = ax.plot_surface(X, Y, Z, cmap='viridis',
                       edgecolor='none', alpha=0.8,
                       antialiased=True)

# 4. Project the contour to the bottom of the Z axis
cset = ax.contourf(X, Y, Z, zdir='z', offset=-2, cmap='viridis', alpha=0.5)

# 5. Formatting and viewing angle
ax.set_zlim(-2, 6)
ax.set_xlabel('X Axis')
ax.set_ylabel('Y Axis')
ax.set_zlabel('Amplitude')
ax.set_title('Topographical Surface Model with Projected Contours')

# Adjust the camera angle for optimal viewing
ax.view_init(elev=25, azim=45)
fig.colorbar(surf, shrink=0.5, aspect=10, label='Elevation')

plt.show()
