"""
Módulo Motor da Simulação
"""
from src.fisica_gravidade.forca_gravitacional import calcular_forcas_diretas
from src.matematica.integradores_verlet import integrador_verlet
from src.simulacao.estado import EstadoSistema
import numpy as np

class MotorSimulacao:
    def __init__(self, estado: EstadoSistema, config, snapshot_interval=10):
        self.estado = estado
        self.config = config
        self.historico_tempo = []
        self.historico_raio_medio = []
        self.snapshot_interval = snapshot_interval
        self.snapshots_posicoes = []

    def forca_total(self, posicoes, velocidades=None):
        aceleracoes = calcular_forcas_diretas(posicoes, self.estado.massas, self.config.suavizacao_gravidade)
        return aceleracoes

    def executar_passo(self):
        nova_pos, nova_vel = integrador_verlet(
            self.estado.posicoes, 
            self.estado.velocidades, 
            self.forca_total, 
            self.config.dt
        )
        self.estado.posicoes = nova_pos
        self.estado.velocidades = nova_vel
        self.estado.tempo_atual += self.config.dt

    def rodar(self):
        passos = int(self.config.tempo_total / self.config.dt)
        print(f"Iniciando simulação: {passos} passos.")
        
        for i in range(passos):
            self.executar_passo()
            if i % 100 == 0:
                print(f"Passo {i}/{passos}", flush=True)
            
            if i % self.snapshot_interval == 0:
                 # Registrar métricas
                 r = np.linalg.norm(self.estado.posicoes, axis=1)
                 self.historico_raio_medio.append(np.mean(r))
                 self.historico_tempo.append(self.estado.tempo_atual)
                 # Guardar cópia para animação (cuidado com memória em simulações longas)
                 self.snapshots_posicoes.append(self.estado.posicoes.copy())
        
        print("Simulação concluída.")
