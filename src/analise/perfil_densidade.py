"""
Módulo Perfil de Densidade
"""
import numpy as np

def calcular_perfil_radial(posicoes, massas, bins=20):
    """
    Calcula rho(r).
    """
    raios = np.linalg.norm(posicoes, axis=1)
    hist, bin_edges = np.histogram(raios, bins=bins, weights=massas)
    
    volumes = (4/3) * np.pi * (bin_edges[1:]**3 - bin_edges[:-1]**3)
    densidades = hist / volumes
    centros = (bin_edges[1:] + bin_edges[:-1]) / 2
    
    return centros, densidades
