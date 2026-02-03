"""
Módulo de Configuração
"""
from src.constantes.universais import ANO, PC
from src.constantes.galacticas import MASSA_GALAXIA_TIPICA

class Configuracao:
    def __init__(self):
        self.dt = 1e5 * ANO # 100 mil anos
        self.tempo_total = 1e9 * ANO # 1 Bilhão de anos
        self.numero_particulas = 1000
        self.massa_total = MASSA_GALAXIA_TIPICA
        self.suavizacao_gravidade = 100 * PC
