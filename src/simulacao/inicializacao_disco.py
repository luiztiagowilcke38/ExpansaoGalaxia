"""
Módulo Inicialização de Disco Exponencial
"""
import numpy as np
from src.constantes.universais import G

def inicializar_disco(n_particulas, massa_total, raio_escala):
    """
    Gera posições e velocidades para um disco exponencial rotacionando.
    Sigma(r) = Sigma0 * exp(-r / Rd)
    """
    posicoes = np.zeros((n_particulas, 3))
    velocidades = np.zeros((n_particulas, 3))
    massas = np.ones(n_particulas) * (massa_total / n_particulas)
    
    # Amostragem radial inversa da CDF do perfil exponencial
    # CDF(r) = 1 - (1 + r/Rd) * exp(-r/Rd) -> invertido numericamente ou por rejeição
    
    # Simplificação: distribuição uniforme em ângulo, exponencial em raio
    u = np.random.rand(n_particulas)
    # R aproximado (não exato para disco exponencial, mas serve para teste visual)
    raios = -raio_escala * np.log(1 - u) 
    
    teta = np.random.rand(n_particulas) * 2 * np.pi
    
    posicoes[:, 0] = raios * np.cos(teta)
    posicoes[:, 1] = raios * np.sin(teta)
    posicoes[:, 2] = np.random.normal(0, raio_escala * 0.05, n_particulas) # Espessura
    
    # Velocidade circular v_c = sqrt(GM(r)/r)
    # Aproximação Kepleriana: M(r) ~ M_total
    v_circ = np.sqrt(G * massa_total / (raios + 1e-10)) # +epsilon
    
    velocidades[:, 0] = -v_circ * np.sin(teta)
    velocidades[:, 1] = v_circ * np.cos(teta)
    
    return posicoes, velocidades, massas
