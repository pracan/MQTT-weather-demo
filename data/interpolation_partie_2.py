import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline

# Vos données originales
T = [
    0.71, 0.71, 0.72, 0.72, 0.73, 0.73, 0.73, 0.74, 0.74,
    0.75, 0.75, 0.75, 0.75, 0.74, 0.74, 0.74, 0.74, 0.74,
    0.73, 0.73, 0.73, 0.69, 0.66, 0.62, 0.59, 0.55, 0.51,
    0.48, 0.44, 0.41, 0.37, 0.37, 0.36, 0.36, 0.35, 0.35,
    0.35, 0.34, 0.34, 0.33, 0.33, 0.33, 0.33, 0.33, 0.33,
    0.34, 0.34, 0.34, 0.34, 0.34, 0.34
]

# Indices des valeurs
k = np.arange(len(T))

# Création d'une fonction spline
cs = CubicSpline(k, T)

# Exemple d'évaluation de la fonction
k_new = np.linspace(0, len(T) - 1, 100)  # Points d'évaluation
T_interp = cs(k_new)  # Valeurs interpolées

# Visualisation
plt.plot(k, T, 'o', label='Données originales')
plt.plot(k_new, T_interp, label='Interpolation par Spline Cubique')
plt.xlabel('Index')
plt.ylabel('Valeurs T')
plt.legend()
plt.title('Interpolation par Spline Cubique')
plt.grid()
plt.show()
