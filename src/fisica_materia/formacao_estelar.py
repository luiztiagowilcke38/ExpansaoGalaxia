"""
Módulo de Formação Estelar
"""
import numpy as np
from src.constantes.universais import G, k_b

def criterio_jeans(densidade, temperatura, massa_media_molecular=2.3e-27):
    """Verifica se uma região de gás é instável gravitacionalmente."""
    # Comprimento de Jeans
    lambda_j = np.sqrt ( (15 * k_b * temperatura) / (4 * np.pi * G * massa_media_molecular * densidade) )
    return lambda_j

def converter_gas_estrela(particulas_gas, dt, eficiencia=0.01):
    """
    Aplica Schmidt law estocástica para converter gás em estrelas.
    taxa_sfr ~ densidade_gas^1.5
    """
    return [] # Lista de novas estrelas
