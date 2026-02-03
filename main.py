import sys
import os
import matplotlib.pyplot as plt

# Adicionar diretório raiz ao path para imports funcionarem
sys.path.append(os.getcwd())

from src.constantes.galacticas import RAIO_DISCO, MASSA_GALAXIA_TIPICA
from src.simulacao.configuracao import Configuracao
from src.simulacao.estado import EstadoSistema
from src.simulacao.inicializacao_disco import inicializar_disco
from src.simulacao.motor import MotorSimulacao
from src.analise.curva_rotacao import calcular_curva_rotacao
from src.analise.perfil_densidade import calcular_perfil_radial
from src.visualizacao.plot_2d import plotar_projecao, plotar_curva_crescimento, plotar_curva_rotacao, plotar_perfil_densidade
from src.visualizacao.animacao import criar_animacao_expansao

def main():
    print("=== Modelo de Crescimento de Galáxia ===")
    
    # 1. Configuração
    config = Configuracao()
    # Ajuste para rodar rápido no teste
    config.n_particulas = 200
    config.dt = config.dt * 10
    
    # 2. Estado Inicial
    print("Inicializando partículas...")
    pos, vel, massas = inicializar_disco(config.numero_particulas, config.massa_total, RAIO_DISCO)
    
    estado = EstadoSistema(config.numero_particulas)
    estado.definir_dados(pos, vel, massas)
    
    # 3. Simulação
    motor = MotorSimulacao(estado, config, snapshot_interval=5)
    motor.rodar()
    
    # 4. Resultados e Visualização
    print("Gerando gráficos...")
    if not os.path.exists("graficos"):
        os.makedirs("graficos")
        
    plotar_projecao(estado.posicoes, "graficos/galaxian_final.png")
    plotar_curva_crescimento(motor.historico_tempo, motor.historico_raio_medio, "graficos/crescimento.png")
    
    # Novos gráficos científicos
    print("Calculando curva de rotação e densidade...")
    raios_rot, v_rot = calcular_curva_rotacao(estado.posicoes, estado.massas)
    plotar_curva_rotacao(raios_rot, v_rot, "graficos/curva_rotacao.png")
    
    raios_dens, densidades = calcular_perfil_radial(estado.posicoes, estado.massas)
    plotar_perfil_densidade(raios_dens, densidades, "graficos/perfil_densidade.png")
    
    # Gerar animação se houver snapshots suficientes
    if len(motor.snapshots_posicoes) > 0:
        criar_animacao_expansao(motor.snapshots_posicoes, "graficos/expansao.gif")

if __name__ == "__main__":
    main()
