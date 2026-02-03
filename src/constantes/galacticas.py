"""
Módulo de Constantes Galácticas
"""
from .universais import M_SOL, PC

# Massa típica de uma galáxia (kg) (Ex: Via Láctea ~ 1e12 M_sol, considerando matéria escura)
MASSA_GALAXIA_TIPICA = 1e12 * M_SOL

# Raio do disco galáctico (m) (Ex: 30 kpc)
RAIO_DISCO = 30000 * PC

# Escala de tempo galáctico (segundos) (~ 100 Milhões de anos)
TEMPO_DINAMICO = 100e6 * 3.1536e7

# Densidade crítica do universo (kg/m^3) (aproximada)
RHO_CRITICA = 8.5e-27
