"""
Módulo Plot 2D
"""
import matplotlib.pyplot as plt
import numpy as np
from src.constantes.galacticas import RAIO_DISCO

def plotar_projecao(posicoes, nome_arquivo):
    plt.style.use('dark_background')
    fig = plt.figure(figsize=(10, 10))
    ax = plt.gca()
    
    # Filtrar outliers para visualização (opcional, ou fixar limites)
    # Vamos fixar em +/- 3 * RAIO_DISCO (~90 kpc)
    limite = 3 * RAIO_DISCO
    
    plt.scatter(posicoes[:, 0], posicoes[:, 1], s=1.0, alpha=0.7, color='cyan')
    
    plt.xlim(-limite, limite)
    plt.ylim(-limite, limite)
    
    plt.xlabel('X (m)')
    plt.ylabel('Y (m)')
    plt.savefig(nome_arquivo, dpi=150)
    plt.close()

def plotar_curva_crescimento(tempo, raio_medio, nome_arquivo):
    plt.figure(figsize=(10, 6))
    plt.plot(tempo, raio_medio, color='cyan')
    plt.style.use('dark_background')
    plt.xlabel('Tempo (s)')
    plt.ylabel('Raio Médio (m)')
    plt.title('Expansão da Galáxia')
    plt.grid(True, alpha=0.3)
    plt.savefig(nome_arquivo)
    plt.close()

def plotar_curva_rotacao(raios, velocidades, nome_arquivo):
    plt.style.use('dark_background')
    plt.figure(figsize=(10, 6))
    
    # Ordenar para o plot fazer sentido
    indices = np.argsort(raios)
    r_ord = raios[indices]
    v_ord = velocidades[indices]
    
    plt.plot(r_ord, v_ord, color='yellow')
    plt.xlabel('Raio (m)')
    plt.ylabel('Velocidade Circular (m/s)')
    plt.title('Curva de Rotação da Galáxia')
    plt.grid(True, alpha=0.3)
    plt.savefig(nome_arquivo)
    plt.close()

def plotar_perfil_densidade(raios, densidades, nome_arquivo):
    plt.style.use('dark_background')
    plt.figure(figsize=(10, 6))
    plt.semilogy(raios, densidades, color='magenta')
    plt.xlabel('Raio (m)')
    plt.ylabel('Densidade (kg/m^3)')
    plt.title('Perfil Radial de Densidade')
    plt.grid(True, alpha=0.3)
    plt.savefig(nome_arquivo)
    plt.close()
