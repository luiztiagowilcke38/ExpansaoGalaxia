"""
Módulo Inicialização de Halo
"""
import numpy as np

def inicializar_halo(n_particulas, massa_total, raio_max):
    """
    Gera halo esférico com distribuição uniforme (simplificado) ou isoterma.
    """
    posicoes = np.random.randn(n_particulas, 3) # Normal distribution
    posicoes = posicoes / np.linalg.norm(posicoes, axis=1)[:, np.newaxis] # Normalize to sphere surface
    raios = np.random.power(1/3, n_particulas) * raio_max # Uniforme volume
    
    posicoes = posicoes * raios[:, np.newaxis]
    velocidades = np.zeros((n_particulas, 3)) # Partir do repouso ou virializar
    massas = np.ones(n_particulas) * (massa_total / n_particulas)
    
    return posicoes, velocidades, massas
