"""
Módulo de Cálculo de Força Gravitacional N-Corpos (Direct Summation)
"""
import numpy as np
from src.constantes.universais import G

def calcular_forcas_diretas(posicoes, massas, suavizacao=0.1):
    """
    Calcula as acelerações gravitacionais para todas as partículas.
    Complexidade O(N^2).
    suavizacao (epsilon): Parâmetro de 'softening' para evitar singularidades
    """
    n = len(massas)
    aceleracoes = np.zeros_like(posicoes)
    
    # Exemplo simplificado e não otimizado para clareza
    # Em produção usaríamos matrizes numpy broadcast ou C/Cython
    # Implementação Vetorizada (MUITO mais rápida)
    # r_j - r_i (N, N, 3)
    # Cria matriz de diferenças: delta_pos[i, j] = posicoes[j] - posicoes[i]
    delta_pos = posicoes[np.newaxis, :, :] - posicoes[:, np.newaxis, :]
    
    # Distâncias ao quadrado (N, N)
    dist_sq = np.sum(delta_pos**2, axis=-1) + suavizacao**2
    
    # Distância (N, N)
    dist = np.sqrt(dist_sq)
    
    # Evitar divisão por zero na diagonal (onde dist ~ suavizacao) com mascara identidade?
    # Mas a suavização já previne singularidade estrita.
    # Precisamos zerar a autogravidade (diagonal)
    np.fill_diagonal(dist, np.inf) # Evita divisão por zero/erro na diagonal se suavização for 0
    
    # Força magnitude F_ij = G * m_i * m_j / r^2
    # Aceleração a_i = sum( G * m_j / r^3 * vec_r )
    # Matriz de massas (N, N) onde M[i,j] = m_j
    mj_grid = massas[np.newaxis, :]
    
    # Fator escalar: G * m_j / (dist^3)
    # (N, N)
    fator = G * mj_grid / (dist**3)
    
    # Aceleração (N, 3): soma sobre j (eixo 1) de fator[i,j] * delta_pos[i,j]
    # delta_pos[i,j] aponta de i para j? 
    # pos[j] - pos[i]. Sim.
    # Força em i devido a j é na direção de j. Então ok.
    
    aceleracoes = np.sum(fator[:, :, np.newaxis] * delta_pos, axis=1)
    
    return aceleracoes
