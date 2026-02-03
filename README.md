# Modelo Matemático de Crescimento de Galáxia

**Autor:** Luiz Tiago Wilcke  
*

 Uma simulação astrofísica para modelar o crescimento e a evolução de uma galáxia. Utilizando equações diferenciais e métodos de N-Corpos, o sistema simula a dinâmica gravitacional, a formação de estruturas e a expansão do disco galáctico.

O projeto é estruturado em **40 módulos** funcionais, cobrindo desde constantes fundamentais até renderização 3D.

## Fundamentação Matemática e Física

O modelo é governado por um conjunto de equações diferenciais parciais e ordinárias que descrevem a interação entre a matéria escura, o gás e as estrelas.

### 1. Dinâmica Gravitacional (N-Corpos)

A evolução temporal das posições $\mathbf{r}_i$ e velocidades $\mathbf{v}_i$ das partículas é dada pela segunda lei de Newton com a lei da Gravitação Universal:

$$
\frac{d^2 \mathbf{r}_i}{dt^2} = -G \sum_{j \neq i} m_j \frac{\mathbf{r}_i - \mathbf{r}_j}{|\mathbf{r}_i - \mathbf{r}_j|^3}
$$

Para evitar singularidades numéricas quando $|\mathbf{r}_i - \mathbf{r}_j| \to 0$, introduzimos um parâmetro de suavização ($\epsilon$):

$$
\mathbf{F}_{ij} = - \frac{G m_i m_j}{(\delta r^2 + \epsilon^2)^{3/2}} (\mathbf{r}_i - \mathbf{r}_j)
$$

### 2. Perfil de Matéria Escura (NFW)

O halo de matéria escura segue o perfil de densidade de Navarro-Frenk-White:

$$
\rho(r) = \frac{\rho_0}{\frac{r}{R_s} \left(1 + \frac{r}{R_s}\right)^2}
$$

O potencial gravitacional associado é:

$$
\Phi_{NFW}(r) = - \frac{4 \pi G \rho_0 R_s^3}{r} \ln \left( 1 + \frac{r}{R_s} \right)
$$

### 3. Fator de Escala Cosmológico

A expansão do universo afeta a métrica do espaço-tempo. O fator de escala $a(t)$ evolui conforme a equação de Friedmann:

$$
H(t)^2 = \left( \frac{\dot{a}}{a} \right)^2 = H_0^2 \left( \Omega_{m,0} a^{-3} + \Omega_{\Lambda,0} \right)
$$

### 4. Instabilidade de Jeans e Formação Estelar

O critério para uma nuvem de gás colapsar e formar estrelas é dado pelo Comprimento de Jeans $\lambda_J$:

$$
\lambda_J = \sqrt{\frac{15 k_B T}{4 \pi G \mu \rho}}
$$

Se o raio da nuvem $R > \lambda_J$, ocorre o colapso.

## Estrutura do Projeto (40 Módulos)

O código está organizado nos seguintes pacotes:

1.  **constantes/**: Definições de constantes universais ($G$, $c$, $k_B$) e galácticas.
2.  **matematica/**: Integradores (RK4, Verlet), cálculo tensorial e estatística.
3.  **fisica_gravidade/**: Potenciais, forças diretas e aproximações (Barnes-Hut, Relatividade).
4.  **fisica_materia/**: Hidrodinâmica (SPH), viscosidade, resfriamento e feedback de supernovas.
5.  **cosmologia/**: Expansão do universo, energia escura e redshift.
6.  **simulacao/**: Configuração, estado do sistema e inicialização de discos/halos.
7.  **analise/**: Cálculo de curvas de rotação, perfis de densidade e taxas de acreção.
8.  **visualizacao/**: Geração de plots 2D/3D e animações da expansão.

## Como Executar

Certifique-se de ter o Python 3.8+ instalado e as dependências:

```bash
pip install numpy matplotlib scipy function
```

Para rodar a simulação padrão e gerar os gráficos:

```bash
python3 main.py
```

Os resultados serão salvos nas pastas:
- `resultados/`: Dados numéricos
- `graficos/`: Imagens e animações (`expansao.gif`, `galaxian_final.png`)

---
*Desenvolvido com foco em rigor físico e modularidade.*
