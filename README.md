## 3D Mathematical Topography with Projections

This project demonstrates how to visualize complex, multi-variable mathematical functions and topographical terrain
models using Python and matplotlib. It leverages the mplot3d toolkit to render a continuous 3D surface and features a
dynamic 2D contour projection to simultaneously illustrate elevation and gradient density.

### Features

3D Surface Rendering: Utilizes plot_surface over a generated meshgrid to create a smooth, anti-aliased 3D terrain map.

- **Contour Projection:** Projects a 2D contour map (contourf) onto the "floor" of the 3D bounding box, providing a
  clear
  visual representation of topographical gradients.


- **Complex Function Visualization:** Maps a custom mathematical function (a hybrid of a Rastrigin-style wave and a
  Gaussian
  basin) to demonstrate how to handle non-linear Z-axis data.


- **Advanced Camera Control:** Customizes the viewing angle using view_init to optimize the perspective of both the 3D
  surface
  and the 2D projection.


- **Integrated Colormapping:** Uses the perceptually uniform viridis colormap across both the surface and the contour,
  tied
  together with a unified colorbar for accurate data reading.

### Prerequisites

This script requires Python 3.x and the following standard data science libraries:

```Bash
pip install matplotlib numpy

```

### Usage

Run the Python script to generate the 3D visualization. An interactive matplotlib window will open, allowing you to
click and drag to rotate the 3D model in real-time.

```Bash
python topography_model.py

```

### Code Structure

The visualization is built in several distinct layers:

- **The Meshgrid (X, Y):** numpy.linspace and numpy.meshgrid are used to create a 100x100 2D spatial plane ranging from
  -5 to
  5 on both axes.


- **The Function (Z):** The height (Z) is calculated across the meshgrid using the formula: Z = sin(sqrt(X^2 + Y^2)) +
  0.1(
  X^2) + 0.1(Y^2).


- **The Surface (ax.plot_surface):** The primary 3D mesh is drawn with an alpha of 0.8 to allow slight transparency,
  preventing the surface from completely obscuring the grid behind it.


- **The Projection (ax.contourf):** The exact same X, Y, and Z data is fed into a 2D contour plot, but forced to render
  at a
  specific Z-axis offset (zdir='z', offset=-2) to sit exactly at the bottom of the graph.

### Customization Guide

To adapt this visualization for your own mathematical models or terrain data:

- **Change the Equation:** Modify the Z = ... variable in the script to represent your own multi-variable
  function.


- **Adjust Grid Resolution**: Change the 100 parameter in np.linspace(-5, 5, 100) to a higher number (e.g., 500) for a
  smoother surface, or a lower number (e.g., 50) to improve rendering performance on older machines.


- **Modify the Projection Floor:** If your Z-data goes below -2, you will need to adjust the offset parameter in the
  ax.contourf function, as well as the ax.set_zlim() lower bound, so the projection doesn't intersect with your 3D
  surface.