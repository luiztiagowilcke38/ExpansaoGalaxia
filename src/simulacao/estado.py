"""
Módulo de Estado do Sistema
"""
import numpy as np

class EstadoSistema:
    def __init__(self, n_particulas):
        self.n = n_particulas
        self.posicoes = np.zeros((n_particulas, 3))
        self.velocidades = np.zeros((n_particulas, 3))
        self.massas = np.zeros(n_particulas)
        self.tipo_particula = np.zeros(n_particulas, dtype=int) # 0: Dark Matter, 1: Gas, 2: Star
        self.tempo_atual = 0.0

    def definir_dados(self, pos, vel, massas):
        self.posicoes = pos
        self.velocidades = vel
        self.massas = massas
