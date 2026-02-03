"""
Módulo Energia Escura
"""
def aceleracao_lambda(posicao, Omega_L, H0):
    """
    Aceleração repulsiva devido à constante cosmológica.
    a = Omega_L * H0^2 * r
    """
    return posicao * Omega_L * (H0 * 3.24e-20)**2
