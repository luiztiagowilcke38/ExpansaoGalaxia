"""
Módulo de Operações Vetoriais Otimizadas
"""
import numpy as np

def magnitude(vetor):
    """Calcula a magnitude de um vetor."""
    return np.linalg.norm(vetor)

def normalizar(vetor):
    """Retorna o vetor unitário."""
    norm = np.linalg.norm(vetor)
    if norm == 0:
        return vetor
    return vetor / norm

def distancia(pos1, pos2):
    """Calcula a distância euclidiana entre dois pontos."""
    return np.linalg.norm(pos1 - pos2)

def diferenca_vetorial(pos1, pos2):
    """Retorna o vetor apontando de pos2 para pos1."""
    return pos1 - pos2
