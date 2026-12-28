---
tipo: calculo
area: proceso
estado: activo
actualizado: 2026-11-29
fuentes:
  - "Memoria_ingenieria_y_mercado.md"
  - "TFG/wiki/09_Motor_Calculo_Python_y_Bases_Datos.md"
  - "TFG/wiki/10_Ingesta_Seminario2_y_Reactores.md"
  - "libros_auxiliares_para_tfg/Turton_Analysis_Synthesis_Design.pdf"
  - "Mi_TFG/Bioprocess_Engineering_Shijie_Liu.pdf"
---

# 13. Formulario Maestro de Ecuaciones de Diseño del TFG

> **Propósito:** Centralizar en un único formulario técnico **todas las ecuaciones de diseño** necesarias para dimensionar reactores, equipos de separación, intercambiadores, tuberías/bombas, recipientes a presión y evaluación económica del TFG, enlazando cada bloque con su script de Python o libro de referencia.
>
> **Enlaces relacionados:** [03_Ingenieria_Proceso_y_Balances.md](03_Ingenieria_Proceso_y_Balances.md) · [08_Biblioteca_y_Fuentes_Externas.md](08_Biblioteca_y_Fuentes_Externas.md) · [09_Motor_Calculo_Python_y_Bases_Datos.md](09_Motor_Calculo_Python_y_Bases_Datos.md) · [10_Ingesta_Seminario2_y_Reactores.md](10_Ingesta_Seminario2_y_Reactores.md)

---

## 1. Reactores Químicos y Biológicos (`R-01`, `R-02`, `R-03`, `BF-01`, `BF-02`, `DA-01`)

### 1.1. Ecuaciones Generales de Diseño (CSTR, $N$-CSTR en Serie y PFR)
*(Metodología de `Mi_TFG\Doc\transcripcion_0/1.txt` y Shijie Liu — Bioprocess Engineering)*

- **Reactor CSTR individual (volumen y tiempo de residencia):**
  $$V_{\text{CSTR}} = \frac{F_{A0} \cdot X_A}{-r_A(X_A)} \qquad ; \qquad \tau = \frac{V}{v_0} = \frac{C_{A0} \cdot X_A}{-r_A(X_A)}$$

- **Batería de $N$ reactores CSTR en serie de igual volumen** *(reduce drásticamente el volumen total frente a 1 solo CSTR en reacciones de orden $n > 0$)*:
  $$V_i = \frac{F_{A0}(X_i - X_{i-1})}{-r_A(X_i)} \qquad ; \qquad \text{Para cinética 1.º orden: } \frac{C_{AN}}{C_{A0}} = \frac{1}{(1 + k \tau_i)^N}$$

- **Reactor Tubular PFR (hidrólisis continua / flujo pistón):**
  $$V_{\text{PFR}} = F_{A0} \int_0^{X_A} \frac{dX_A}{-r_A(X_A)}$$

- **Factor de llenado y volumen geométrico real:**
  $$V_{\text{real}} = \frac{V_{\text{útil}}}{f_{\text{llenado}}} \qquad (f_{\text{llenado}} = 0,75\text{–}0,85 \text{ en fermentadores con espuma/}\text{CO}_2;\; 0,80\text{–}0,90 \text{ en tanques agitados})$$

### 1.2. Hidrólisis Ácida (`R-01`) y Pretratamiento Organosolv (`R-02`)

- **Factor de severidad combinado ($CS$ / $R_0$):**
  $$R_0 = t \cdot \exp\!\left(\frac{T - 100}{14,75}\right) \qquad ; \qquad \log R_0' = \log R_0 - \text{pH}$$
  *(donde $t$ está en minutos y $T$ en °C; rige la solubilización de xilano vs. degradación a furfural).*

- **Cinética consecutiva de hidrólisis de hemicelulosa (Saeman / pseudoprimer orden):**
  $$\text{Xilano} \xrightarrow{k_1} \text{Xilosa} \xrightarrow{k_2} \text{Furfural} \xrightarrow{k_3} \text{Humina}$$
  $$k_i = A_i \, C_{\text{H}_2\text{SO}_4}^{m_i} \exp\!\left(-\frac{E_{a,i}}{R T}\right)$$

- **Superficie de Respuesta (RSM) para rendimientos de pretratamiento:**
  $$Y = \beta_0 + \sum_{i} \beta_i x_i + \sum_{i} \beta_{ii} x_i^2 + \sum_{i<j} \beta_{ij} x_i x_j$$

### 1.3. Hidrólisis Enzimática (`R-03`) y Fermentación (`BF-01`, `BF-02`)

- **Modelo semiempírico de Chrastil (sacarificación enzimática heterogénea):**
  $$P(t) = P_\infty \left[ 1 - \exp\!\left(-k \, E_0 \, t\right) \right]^n$$
  *(donde $P_\infty$ es la concentración máxima de azúcares reductores, $E_0$ la carga enzimática de Cellic CTec2, $k$ la constante de velocidad y $n$ el parámetro de resistencia difusional de la matriz lignocelulósica).*

- **Cinética de crecimiento microbiano con inhibición por sustrato y etanol (Monod-Luong / Levenspiel):**
  $$\mu = \mu_{\text{máx}} \left(\frac{S}{K_S + S + S^2/K_I}\right) \left(1 - \frac{P}{P_{\text{máx}}}\right)^m \qquad ; \qquad r_X = \mu X \qquad ; \qquad r_P = \frac{1}{Y_{P/X}} r_X + m_P X$$

### 1.4. Digestión Anaerobia de Vinazas y Efluentes (`DA-01`)

- **Dimensionamiento por Carga Orgánica Volúmica (OLR / COV):**
  $$V_{\text{DA}} = \frac{Q_{\text{efluente}} \cdot \text{DQO}_{\text{entrada}}}{\text{OLR}} \qquad (\text{OLR} \approx 8\text{–}15\text{ kg DQO}/(\text{m}^3\cdot\text{d}) \text{ en reactor UASB/EGSB mesófilo a } 37\,{}^{\circ}\text{C})$$

- **Producción teórica de metano (condiciones normales):**
  $$Q_{\text{CH}_4} = 0,35 \, \frac{\text{Nm}^3\text{ CH}_4}{\text{kg DQO}_{\text{elim}}} \cdot \eta_{\text{DQO}} \cdot Q_{\text{efluente}} \cdot \text{DQO}_{\text{entrada}}$$

---

## 2. Separación: Flash, Filtración, Centrifugación, Destilación y Adsorción

### 2.1. Tanque Flash Organosolv (`V-101`)
- **Ecuación de Rachford-Rice** (para hallar la fracción vaporizada $\psi = V/F$):
  $$f(\psi) = \sum_{i=1}^{N_c} \frac{z_i (K_i - 1)}{1 + \psi (K_i - 1)} = 0 \qquad ; \qquad x_i = \frac{z_i}{1 + \psi (K_i - 1)} \qquad ; \qquad y_i = K_i x_i$$

- **Velocidad crítica de arrastre de gotas (Souders-Brown) para diámetro del tambor flash:**
  $$v_{\text{máx}} = K_{\text{SB}} \sqrt{\frac{\rho_L - \rho_V}{\rho_V}} \qquad ; \qquad D_{\text{flash}} = \sqrt{\frac{4 \, Q_V}{\pi \, (0,8 \, v_{\text{máx}})}}$$

### 2.2. Centrífugas Decantadoras (`C-01`, `CF-01`, `CF-02`) y Filtros (`F-01`, `F-02`)
- **Escalamiento de centrífugas por factor Sigma ($\Sigma$):**
  $$\frac{Q_1}{\Sigma_1} = \frac{Q_2}{\Sigma_2} = 2 \, v_g \qquad \text{con } v_g = \frac{d_p^2 (\rho_s - \rho_L) g}{18 \mu}$$

- **Ecuación de filtración a presión constante (torta incompresible):**
  $$\frac{t}{V} = \frac{\mu \, \alpha_c \, c}{2 \, A^2 \, \Delta P} V + \frac{\mu \, R_m}{A \, \Delta P}$$

### 2.3. Destilación (`Z-01`, `TKR-01`, `D-01`) y Absorción Biogás (`A-02`)
- **Método corto Fenske–Underwood–Gilliland:**
  $$N_{\text{mín}} = \frac{\ln\!\left[\left(\frac{x_{LK}}{x_{HK}}\right)_D \left(\frac{x_{HK}}{x_{LK}}\right)_B\right]}{\ln \alpha_{LK/HK}} \qquad ; \qquad R_{\text{op}} = (1,2\text{–}1,5)\, R_{\text{mín}} \qquad ; \qquad N_{\text{real}} = \frac{N_{\text{teórico}}}{E_o}$$

- **Altura de columna de relleno (`A-02` Water Scrubbing de $\text{CO}_2$ a 10 bar):**
  $$Z = H_{OG} \cdot N_{OG} \qquad \text{con } N_{OG} = \int_{y_2}^{y_1} \frac{dy}{y - y^*}$$

### 2.4. Adsorción en Carbón Activo (`A-01`) y Tamices Moleculares 3Å (`A-03A/B`)
- **Isotermas de equilibrio (Freundlich / Langmuir) para furfural y deshidratación azeotrópica:**
  $$q_e = K_F \, C_e^{1/n} \qquad \text{(Freundlich)} \qquad ; \qquad q_e = \frac{q_{\text{máx}} K_L C_e}{1 + K_L C_e} \qquad \text{(Langmuir)}$$

- **Masa de adsorbente por ciclo PSA (`A-03A/B`):**
  $$m_{\text{tamiz}} = \frac{\dot{m}_{\text{H}_2\text{O,ads}} \cdot t_{\text{ciclo}}}{q_{\text{útil}} \cdot \eta_{\text{lecho}}}$$

---

## 3. Transferencia de Calor (`E-01..E-06`), Secado (`S-01`, `S-02`) y Caldera (`Q-01`)

- **Ecuación fundamental de diseño de intercambiadores:**
  $$\dot{Q} = \dot{m}_c c_{p,c} (T_{c,\text{sal}} - T_{c,\text{ent}}) = \dot{m}_h c_{p,h} (T_{h,\text{ent}} - T_{h,\text{sal}}) = U \cdot A \cdot F_T \cdot \Delta T_{\text{lm}}$$
  $$\Delta T_{\text{lm}} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1 / \Delta T_2)} \qquad ; \qquad \frac{1}{U} = \frac{1}{h_i} + R_{f,i} + \frac{e}{k_w} + R_{f,o} + \frac{1}{h_o}$$

- **Correlación de Dittus-Boelter (flujo turbulento interno, $Re > 10^4$):**
  $$Nu = \frac{h D_i}{k} = 0,023 \, Re^{0,8} \, Pr^n \qquad (n = 0,4 \text{ calentamiento},\; n = 0,3 \text{ enfriamiento})$$

- **Balance de agua evaporada en secadero rotatorio (`S-01`):**
  $$\dot{m}_{\text{H}_2\text{O,evap}} = \dot{m}_{\text{b.s.}} \left(\frac{w_1}{1 - w_1} - \frac{w_2}{1 - w_2}\right) \qquad \left(\text{En hoja: } 17.301 \left[\frac{0,40}{0,60} - \frac{0,08}{0,92}\right] = 10.030\text{ kg/h}\right)$$

- **Potencia eléctrica en turbogenerador de contrapresión (`Q-01`, `3,0 MW`):**
  $$\dot{W}_e = \dot{m}_{\text{vapor}} \cdot (h_{\text{ent}} - h_{\text{sal},s}) \cdot \eta_{\text{iso}} \cdot \eta_{\text{mec}} \cdot \eta_{\text{gen}}$$

---

## 4. Hidráulica, Tuberías y Bombas *(Motor Python `F:\universidad\TFG\Programacion`)*

*(Implementado directamente en `Calculo.py`, `Calculo_tuberias_y_bombas.py`, `transport_selector.py`, `Vapor.py` y `modelo_bomba.py` — ver [09_Motor_Calculo_Python_y_Bases_Datos.md](09_Motor_Calculo_Python_y_Bases_Datos.md))*

- **Balance de energía mecánica (Bernoulli generalizado):**
  $$\frac{P_1}{\rho g} + \frac{v_1^2}{2g} + z_1 + H_B = \frac{P_2}{\rho g} + \frac{v_2^2}{2g} + z_2 + h_f + \sum h_s$$

- **Pérdidas de carga por fricción (Darcy-Weisbach) y singulares:**
  $$h_f = f \frac{L}{D} \frac{v^2}{2g} \qquad ; \qquad \sum h_s = \left(\sum K_i\right) \frac{v^2}{2g}$$

- **Factor de fricción de Colebrook-White (resuelto por método de Brent en `Calculo.py`):**
  $$\frac{1}{\sqrt{f}} = -2 \log_{10}\!\left(\frac{\varepsilon / D}{3,7} + \frac{2,51}{Re \sqrt{f}}\right)$$

- **Flujo isotermo de gas compresible (`Calculo.py`, `tipo_fluido="gas"`, solo válido en tuberías sin aislar/enterradas, $|T-T_{\text{amb}}|\le 15\text{ K}$, $L/D$ grande y baja presión, verificando $Ma < 1/\sqrt{\gamma}$):**
  $$P_1^2 - P_2^2 = G^2 \frac{R T Z}{M} \left(f \frac{L}{D} + 2 \ln\frac{P_1}{P_2}\right)$$

- **Flujo compresible no isotermo / adiabático y válvulas (`Calculo.py`: `integrar_gas_no_isotermo` y `calcular_linea_gas_por_tramos`):**
  - En tuberías aisladas ($U_{\text{ext}} \approx 0$), cortas o con $|T - T_{\text{amb}}| > 15\text{ K}$ se integran las EDOs acopladas de $dP/dx$ y $dT/dx$ (fricción, aceleración, gravedad, efecto Joule–Thomson $\mu_{JT}$ y transferencia térmica $U_{\text{ext}}\pi D(T-T_{\text{amb}})$) verificando bloqueo sónico ($Ma < 1$).
  - En válvulas reguladoras/reductoras se corta el tramo y se aplica expansión rápida **isoentálpica** ($\Delta T = -\mu_{JT}\Delta P$) antes de continuar el tramo siguiente.

- **Potencia de bombeo y cavitación ($\text{NPSH}$):**
  $$\dot{W}_{\text{eje}} = \frac{\rho \, g \, Q \, H_B}{\eta_{\text{bomba}}} \qquad ; \qquad \text{NPSH}_d = \frac{P_{\text{asp}} - P_v(T)}{\rho g} + z_{\text{asp}} - h_{f,\text{asp}} \ge \text{NPSH}_r + 0,5\text{ m}$$

---

## 5. Diseño Mecánico de Recipientes a Presión (ASME VIII Div. 1)

- **Espesor mínimo de envolvente cilíndrica sometida a presión interna ($P_d = 1,1 \cdot P_{\text{op}}$):**
  $$t_{\text{cil}} = \frac{P_d \, R_i}{S \, E - 0,6 \, P_d} + C_{\text{corr}}$$

- **Espesor mínimo de fondo semielíptico 2:1:**
  $$t_{\text{fondo}} = \frac{P_d \, D_i}{2 \, S \, E - 0,2 \, P_d} + C_{\text{corr}}$$
  *(donde $S$ es la tensión admisible del material a $T_{\text{diseño}}$, $E$ la eficiencia de soldadura `0,85–1,00` y $C_{\text{corr}}$ el sobreespesor de corrosión `1,5–3,0 mm`).*

---

## 6. Evaluación Económica del Proyecto (OGP / Turton)

*(Referencia: `Turton — Analysis, Synthesis, and Design of Chemical Processes` en `F:\universidad\libros_auxiliares_para_tfg\`)*

- **Regla de potencia / Factor de escala de Williams:**
  $$C_2 = C_1 \left(\frac{S_2}{S_1}\right)^n \qquad (n \approx 0,6 \text{ regla de los seis décimos})$$

- **Actualización temporal por índice CEPCI:**
  $$C_{\text{actual}} = C_{\text{base}} \left(\frac{\text{CEPCI}_{\text{actual}}}{\text{CEPCI}_{\text{base}}}\right)$$

- **Método del Coste de Módulo Desnudo (Turton):**
  $$\log_{10} C_p^0 = K_1 + K_2 \log_{10}(A) + K_3 [\log_{10}(A)]^2 \qquad ; \qquad C_{BM} = C_p^0 \, F_{BM} = C_p^0 (B_1 + B_2 F_M F_P)$$
  $$C_{TM} = 1,18 \sum C_{BM} \qquad ; \qquad C_{GR} = C_{TM} + 0,50 \sum C_{BM}^0$$

- **Coste de Fabricación sin depreciación ($\text{COM}_d$, Turton):**
  $$\text{COM}_d = 0,180 \, \text{FCI} + 2,73 \, C_{OL} + 1,23 \, (C_{UT} + C_{WT} + C_{RM})$$

- **Indicadores de rentabilidad financiera (VAN, TIR y Payback):**
  $$\text{VAN} = -I_0 + \sum_{t=1}^{n} \frac{FC_t}{(1 + r)^t} \qquad ; \qquad \text{VAN}(\text{TIR}) = 0 \qquad ; \qquad FC_t = (I_t - C_t - D_t)(1 - \tau_{\text{IS}}) + D_t$$
