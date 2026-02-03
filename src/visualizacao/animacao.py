"""
Módulo Animação
"""
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np

def criar_animacao_expansao(snapshots_posicoes, nome_arquivo):
    print("Gerando animação...")
    fig, ax = plt.subplots(figsize=(8, 8))
    plt.style.use('dark_background')
    
    lim = np.max(np.abs(snapshots_posicoes[0])) * 2
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    
    scat = ax.scatter([], [], s=0.5, color='cyan', alpha=0.6)
    
    def init():
        scat.set_offsets(np.empty((0,2)))
        return scat,
        
    def update(frame):
        pos = snapshots_posicoes[frame]
        scat.set_offsets(pos[:, :2])
        return scat,
        
    ani = animation.FuncAnimation(fig, update, frames=len(snapshots_posicoes),
                                  init_func=init, blit=True)
    
    ani.save(nome_arquivo, writer='pillow', fps=15)
    plt.close()
    print(f"Animação salva em {nome_arquivo}")
