"""
Módulo Redshift
"""
def calcular_redshift(fator_escala_a):
    """
    z = 1/a - 1
    """
    if fator_escala_a == 0: return float('inf')
    return (1.0 / fator_escala_a) - 1.0
