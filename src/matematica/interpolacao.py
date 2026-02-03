"""
Módulo de Interpolação
"""
import numpy as np
from scipy import interpolate

def interpolacao_linear(x, y, x_novo):
    """Realiza interpolação linear 1D."""
    f = interpolate.interp1d(x, y, kind='linear', fill_value="extrapolate")
    return f(x_novo)

def interpolacao_spline(x, y, x_novo):
    """Realiza interpolação spline cúbica."""
    f = interpolate.interp1d(x, y, kind='cubic', fill_value="extrapolate")
    return f(x_novo)
