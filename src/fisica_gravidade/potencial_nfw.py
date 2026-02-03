"""
Módulo de Perfil de Densidade NFW (Navarro-Frenk-White)
"""
import numpy as np
from src.constantes.universais import G

def densidade_nfw(r, rho_0, r_s):
    """
    Calcula a densidade no raio r para um halo NFW.
    rho(r) = rho_0 / ((r/Rs) * (1 + r/Rs)^2)
    """
    if r == 0:
        return np.inf
    x = r / r_s
    return rho_0 / (x * (1 + x)**2)

def massa_encerrada_nfw(r, rho_0, r_s):
    """Calcula a massa encerrada dentro de um raio r para perfil NFW."""
    x = r / r_s
    return 4 * np.pi * rho_0 * r_s**3 * (np.log(1 + x) - x / (1 + x))

def potencial_nfw(r, rho_0, r_s):
    """Calcula o potencial NFW."""
    if r == 0:
        return -4 * np.pi * G * rho_0 * r_s**2 # Limite quando r->0
    x = r / r_s
    return -4 * np.pi * G * rho_0 * r_s**2 * (np.log(1 + x) / x)
