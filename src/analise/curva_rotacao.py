"""
Módulo Curva de Rotação
"""
import numpy as np
from src.constantes.universais import G

def calcular_curva_rotacao(posicoes, massas, n_bins=20):
    """
    Calcula velocidade circular Vc(r) = sqrt(GM(<r)/r).
    """
    raios = np.linalg.norm(posicoes, axis=1)
    indices_ordenados = np.argsort(raios)
    
    raios_ord = raios[indices_ordenados]
    massas_ord = massas[indices_ordenados]
    massa_acumulada = np.cumsum(massas_ord)
    
    # Binning para suavizar
    bins = np.linspace(raios_ord[0], raios_ord[-1], n_bins)
    velocidades = []
    
    for r in bins:
        idx = np.searchsorted(raios_ord, r)
        if idx >= len(massa_acumulada): idx = -1
        m_enc = massa_acumulada[idx]
        if r > 0:
            v = np.sqrt(G * m_enc / r)
        else:
            v = 0
        velocidades.append(v)
        
    return bins, np.array(velocidades)
