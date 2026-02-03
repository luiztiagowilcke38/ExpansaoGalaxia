"""
Módulo de Conversão de Unidades
"""
from .universais import M_SOL, PC, ANO

def kg_para_massa_solar(kg):
    """Converte quilogramas para massas solares."""
    return kg / M_SOL

def metros_para_kpc(metros):
    """Converte metros para kiloparsecs."""
    return metros / (1000 * PC)

def segundos_para_bilhoes_anos(segundos):
    """Converte segundos para bilhões de anos (Gyr)."""
    return segundos / (1e9 * ANO)

def massa_solar_para_kg(m_sol):
    return m_sol * M_SOL

def kpc_para_metros(kpc):
    return kpc * 1000 * PC
