"""
Módulo de Correções de Relatividade Geral
"""
from src.constantes.universais import G, c
import numpy as np

def precessao_schwarzschild(posicao, velocidade, massa_central):
    """
    Termo de correção para precessão do periélio (simplificado).
    V_eff = -GM/r + L^2/2r^2 - GML^2/c^2r^3
    """
    r = np.linalg.norm(posicao)
    if r == 0: return np.zeros(3)
    
    L_vec = np.cross(posicao, velocidade)
    L2 = np.dot(L_vec, L_vec)
    
    termo_relativistico = - (3 * G * massa_central * L2) / (c**2 * r**4) # Força extra (aproximada, derivada do potencial efetivo)
    
    direcao = posicao / r
    return termo_relativistico * direcao
