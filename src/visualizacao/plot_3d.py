"""
Módulo Plot 3D
"""
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def plotar_3d(posicoes, nome_arquivo):
    fig = plt.figure(figsize=(10, 10))
    ax = fig.add_subplot(111, projection='3d')
    # Amostra para não pesar
    amostra = posicoes[:1000] 
    ax.scatter(amostra[:,0], amostra[:,1], amostra[:,2], s=0.5, c='white')
    plt.style.use('dark_background')
    plt.savefig(nome_arquivo)
    plt.close()
