"""
Módulo Integrador Runge-Kutta de 4ª Ordem
"""

def integrador_rk4(estado_atual, dt, funcao_derivada):
    """
    Aplica um passo de RK4.
    estado_atual: numpy array
    dt: passo de tempo
    funcao_derivada: função f(estado, t) que retorna a derivada
    """
    k1 = funcao_derivada(estado_atual)
    k2 = funcao_derivada(estado_atual + 0.5 * dt * k1)
    k3 = funcao_derivada(estado_atual + 0.5 * dt * k2)
    k4 = funcao_derivada(estado_atual + dt * k3)
    
    novo_estado = estado_atual + (dt / 6.0) * (k1 + 2*k2 + 2*k3 + k4)
    return novo_estado
