"""
Módulo Integrador Velocity Verlet
"""

def integrador_verlet(posicao, velocidade, aceleracao_func, dt, massa=None):
    """
    Aplica um passo de Velocity Verlet.
    Ideal para conservação de energia em sistemas hamiltonianos.
    """
    aceleracao_atual = aceleracao_func(posicao, velocidade)
    
    nova_posicao = posicao + velocidade * dt + 0.5 * aceleracao_atual * dt**2
    
    # Precisamos da aceleração na nova posição
    # Nota: Em uma simulação real de N-Corpos, isso requer recalcular forças
    nova_aceleracao = aceleracao_func(nova_posicao, velocidade) # Simplificação: velocidade não usada na força conservativa
    
    nova_velocidade = velocidade + 0.5 * (aceleracao_atual + nova_aceleracao) * dt
    
    return nova_posicao, nova_velocidade
