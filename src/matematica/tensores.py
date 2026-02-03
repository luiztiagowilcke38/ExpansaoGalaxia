"""
Módulo de Cálculo Tensorial Básico
"""
import numpy as np

def tensor_metric(a):
    """
    Retorna uma métrica de FLRW simplificada para um universo plano.
    ds^2 = -c^2 dt^2 + a(t)^2 (dx^2 + dy^2 + dz^2)
    """
    g = np.zeros((4, 4))
    g[0, 0] = -1
    g[1, 1] = a**2
    g[2, 2] = a**2
    g[3, 3] = a**2
    return g

def traco_tensor(tensor):
    """Calcula o traço de um tensor (soma da diagonal)."""
    return np.trace(tensor)
