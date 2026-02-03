"""
Módulo Fundo Cósmico
"""
def temperatura_cmb(z):
    """
    Temperatura da radiação de fundo em função do redshift.
    T(z) = T0 * (1 + z)
    """
    T0 = 2.725 # K
    return T0 * (1 + z)
