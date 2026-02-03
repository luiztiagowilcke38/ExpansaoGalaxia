"""
Módulo de Potencial Newtoniano
"""
import numpy as np
from src.constantes.universais import G

def potencial_ponto_massa(massa, raio):
    """Calcula o potencial gravitacional de uma massa pontual U = -GM/r."""
    if raio <= 0:
        return -np.inf # Singularidade
    return -G * massa / raio

def forca_ponto_massa(massa, vetor_posicao, massa_teste=1.0):
    """Calcula a força gravitacional exercida pela massa em uma massa de teste."""
    raio = np.linalg.norm(vetor_posicao)
    if raio == 0:
        return np.zeros_like(vetor_posicao)
    direcao = vetor_posicao / raio
    return -(G * massa * massa_teste / raio**2) * direcao
