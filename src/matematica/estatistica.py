"""
Módulo de Estatística
"""
import numpy as np

def gerar_distribuicao_normal(media, desvio_padrao, tamanho):
    """Gera números aleatórios com distribuição normal."""
    return np.random.normal(media, desvio_padrao, tamanho)

def calcular_centro_massa(posicoes, massas):
    """Calcula o vetor do centro de massa."""
    total_massa = np.sum(massas)
    if total_massa == 0:
        return np.zeros(posicoes.shape[1])
    return np.sum(posicoes * massas[:, np.newaxis], axis=0) / total_massa
