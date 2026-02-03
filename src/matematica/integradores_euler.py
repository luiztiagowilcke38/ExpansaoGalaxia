"""
Módulo Integrador de Euler
"""

def integrador_euler(estado_atual, dt, funcao_derivada):
    """
    Aplica um passo de Euler.
    y_{n+1} = y_n + dt * f(y_n, t)
    """
    derivada = funcao_derivada(estado_atual)
    novo_estado = estado_atual + dt * derivada
    return novo_estado
