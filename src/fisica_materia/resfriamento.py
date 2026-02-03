"""
Módulo de Resfriamento Radiativo
"""
import numpy as np

def taxa_resfriamento(temperatura, densidade, metalicidade):
    """
    Retorna a taxa de perda de energia por unidade de volume (Lambda(T)).
    Baseado em curvas de resfriamento atômico.
    """
    # Exemplo simples: Lei de potência
    if temperatura < 1e4:
        return 0 # Corte de baixa temperatura
    return 1e-23 * densidade**2 * np.sqrt(temperatura) # Simplificado
