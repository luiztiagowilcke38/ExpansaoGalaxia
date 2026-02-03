"""
Módulo Fator de Escala
"""
import numpy as np

def evolucao_fator_escala(t, H0=70.0, Omega_M=0.3, Omega_L=0.7):
    """
    Calcula a(t) resolvendo a equação de Friedmann simplificada.
    H ~= H0 * sqrt(Omega_M * a^-3 + Omega_L)
    """
    # Para universo dominado por Lambda-CDM a analítica é complexa, retorna aproximação linear para t pequeno
    # ou solução exacta para universo plano.
    # a(t) ~ (sinh(1.5 * sqrt(Omega_L) * H0 * t))^(2/3)
    
    termo = 1.5 * np.sqrt(Omega_L) * (H0 * 3.24e-20) * t # Convertendo H0 km/s/Mpc -> 1/s
    return np.sinh(termo)**(2.0/3.0)
