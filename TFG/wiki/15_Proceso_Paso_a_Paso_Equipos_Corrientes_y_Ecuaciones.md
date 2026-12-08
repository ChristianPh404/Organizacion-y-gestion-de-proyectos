---
tipo: referencia_maestra
area: proceso
estado: verificado
actualizado: 2026-12-07
fuentes:
  - "Planos_DWG/Fatima.dwg (MPRE y D_bloques)"
  - "F:\\universidad\\TFG\\Programacion\\diseno_equipos.py"
  - "F:\\universidad\\TFG\\Programacion\\cinetica_y_destilacion.py"
  - "TFG/TOMO1/generar_capitulo7_tex.py"
  - "TFG/wiki/03_Ingenieria_Proceso_y_Balances.md"
  - "TFG/wiki/11_Datos_Maestros_Mercado_Localizacion_Implantacion.md"
  - "TFG/wiki/12_Lista_Maestra_Corrientes_y_Componentes.md"
  - "TFG/wiki/13_Formulario_Ecuaciones_de_Diseno.md"
  - "TFG/Memoria_ingenieria_y_mercado.md"
---

# 15. Proceso Paso a Paso: Equipos, Corrientes (`C-XX`), Reacciones y Ecuaciones de Diseño

> **Propósito:** Documento técnico verificado de referencia única (sin aproximaciones ni suposiciones no documentadas) que recorre **equipo a equipo** toda la biorrefinería oleícola por vía enzimática y Organosolv (`120.000 t b.s./año`, `6.936 h/año`, `17.301 kg b.s./h`), enlazando exactamente las corrientes numeradas `C-XX` de `MPRE` y `D_bloques` con las reacciones químicas, balances, constantes calibradas y ecuaciones de diseño junto con su **fuente exacta** en el repositorio del TFG.
>
> **Enlaces relacionados:** [00_INDICE_SEGUNDO_CEREBRO.md](00_INDICE_SEGUNDO_CEREBRO.md) · [03_Ingenieria_Proceso_y_Balances.md](03_Ingenieria_Proceso_y_Balances.md) · [11_Datos_Maestros_Mercado_Localizacion_Implantacion.md](11_Datos_Maestros_Mercado_Localizacion_Implantacion.md) · [12_Lista_Maestra_Corrientes_y_Componentes.md](12_Lista_Maestra_Corrientes_y_Componentes.md) · [13_Formulario_Ecuaciones_de_Diseno.md](13_Formulario_Ecuaciones_de_Diseno.md)

---

## 0. Base de Diseño Común y Composición de las 3 Campañas (`B-5*`)

- **Capacidad nominal anual** (`11_Datos_Maestros`, `diseno_equipos.py`): 120.000 t b.s./año operados en régimen continuo de **6.936 h/año** (289 días/año, 24 h/día), con factor de sobrediseño estándar $f_{\text{sd}} = 1,15$ (`diseno_equipos.py`):

$$
\dot{m}_{\text{b.s.}} = \frac{120.000 \times 10^3\text{ kg}}{6.936\text{ h}} = 17.301,04\text{ kg b.s./h}
$$

- **Criterio de doble base química** (`03_Ingenieria_Proceso_y_Balances.md`, Sec. 1):
  - **Preacondicionamiento (`CT`, `CL-01`, `AS-01`, `I-01`, `S-01`, `T-02/03`, `TR-01`):** usa humedades y propiedades físicas reales de campo (*Morán-Alarcón et al., 2026; Romero-García et al., 2022*).
  - **Reactores y separación (`R-01` en adelante):** usa la base polimérica estructural normalizada de Aspen Plus (*Jafari-Gohargan et al., 2026, Tabla 2*).

| Campaña (Color en `MPRE`) | Biomasa | Producción (t b.s./año) | Horas/año | Humedad entrada $w_0$ | $d_{80}$ entrada | Índice Bond $W_i$ (kWh/t) | Glucano / Galactano / Xilano / Lignina (% p/p norm.) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **B-1** *(Naranja)* | Hueso de aceituna | 15.000 | 867 h | 8,0 % | 4,5 mm | 195 | 38,27 / 9,84 / 23,36 / 28,53 |
| **B-2** *(Verde)* | Hoja de olivo | 40.000 | 2.312 h | 40,0 % | 25,0 mm | 138 | 53,00 / 20,64 / 8,34 / 18,02 |
| **B-4** *(Azul)* | Madera de poda | 65.000 | 3.757 h | 20,0 % | 80,0 mm | 242 | 33,23 / 30,99 / 16,00 / 19,78 |

---

## Etapa 1 — Recepción y Preacondicionamiento Mecánico y Térmico (3 Campañas)

### 1.1. Recepción y transporte inicial (`CT-01A`, `CT-01B`, `CT-01C`)
- **Función:** Alimentación independiente de cada campaña desde silos/parque de biomasa hacia su etapa previa específica.
- **Corrientes:**
  - `C-01A` *(Naranja, B-1)*: Hueso de aceituna (20 °C, 1 bar, $w_0 = 8\,\%$, $\rho_{\text{ap}} = 680\text{ kg/m}^3$) $\rightarrow$ `CT-01A` $\rightarrow$ `I-01`.
  - `C-01B` *(Verde, B-2)*: Hoja de olivo (20 °C, 1 bar, $w_0 = 40\,\%$, $\rho_{\text{ap}} = 220\text{ kg/m}^3$, con ~2 % p/p de piedras/tierra) $\rightarrow$ `CT-01B` $\rightarrow$ `CL-01`.
  - `C-01C` *(Azul, B-4)*: Madera de poda (20 °C, 1 bar, $w_0 = 20\,\%$, $\rho_{\text{ap}} = 320\text{ kg/m}^3$) $\rightarrow$ `CT-01C` $\rightarrow$ `AS-01`.
- **Balance de agua de entrada** (`diseno_equipos.py`):

$$
\dot{m}_{\text{H}_2\text{O},0} = \dot{m}_{\text{b.s.}} \cdot \frac{w_0}{1 - w_0}
$$

### 1.2. Despedradora / Separador por gravedad (`CL-01`, solo Campaña B-2)
- **Entradas:** `C-01B` (hoja bruta con piedras/tierra).
- **Salidas:** `C-01D` (hoja limpia hacia `I-01`) y `C-49` (rechazo mineral de piedras y tierra a gestión de residuos, ~2 % de la masa húmeda entrante).
- **Función y balance** (`diseno_equipos.py`): Separación densimétrica previa para proteger los filos del molino de cuchillas `T-03` y evitar chispas (riesgo ATEX).

$$
\dot{m}_{\text{C-01B}} = \dot{m}_{\text{C-01D}} + \dot{m}_{\text{C-49}}
$$

### 1.3. Astilladora primaria de tambor (`AS-01` / `AST-01`, solo Campaña B-4)
- **Entradas:** `C-01C` (ramas y leña de poda, $d_{80} = 80\text{ mm}$).
- **Salidas:** `C-01E` (astilla G30 de $d_{80} = 22\text{ mm}$, 24 °C, hacia `I-01`).
- **Ecuación de diseño** (`diseno_equipos.py`, línea 773; *Esteban & Carrasco, 2006*): con consumo específico $e_{\text{ast}} = 11,5\text{ kWh/t}$, $f_{\text{sd}} = 1,15$ y rendimiento mecánico $\eta_m = 0,85$:

$$
P_{\text{AS-01}} = \frac{\dot{m}_{\text{C-01C}} \cdot e_{\text{ast}} \cdot f_{\text{sd}}}{\eta_m} \implies P_{\text{inst}} \approx 405,3\text{ kW}
$$

### 1.4. Separador magnético / Electroimán (`I-01`, común a las 3 campañas)
- **Entradas:** `C-01A` (B-1), `C-01D` (B-2) o `C-01E` (B-4) según campaña activa.
- **Salidas:** `C-01F` (biomasa libre de férricos hacia `CT-02A` $\rightarrow$ `S-01` o bypass `C-01G`) y `C-48` (rechazo metálico férrico, límite de batería).
- **Función:** Retención de elementos metálicos (alambres, tornillos de poda/recolección) antes de secado y molienda.

### 1.5. Secadero rotatorio directo (`S-01`, activo en B-2 y B-4; *bypass* `C-01G` en B-1)
- **Entradas:** `C-01F` (biomasa húmeda en B-2 y B-4) + gases calientes de secado. En campaña B-1 el hueso ya llega al 8 % de humedad y sigue el *bypass* `C-01G` evitando consumo térmico innecesario.
- **Salidas:** `C-02A` (madera seca al 8 % hacia `CT-02B` $\rightarrow$ `T-02`) o `C-02B` (hoja seca al 8 % hacia `T-03`), más vahos húmedos agotados (en B-2 gobierna la evaporación: 10.030 kg/h de agua).
- **Ecuaciones de diseño** (`diseno_equipos.py`, `13_Formulario`, Sec. 3; *Mujumdar, 2014; Perry Cap. 12*): con humedad objetivo $w_{\text{obj}} = 0,08$, capacidad evaporativa volumétrica $X_v = 45\text{ kg}/(\text{m}^3\cdot\text{h})$, relación $L/D = 8$ y calor latente $\lambda_{\text{vap}} = 2.450\text{ kJ/kg}$ (factor térmico $1,28$):

$$
\dot{m}_{\text{H}_2\text{O,evap}} = \dot{m}_{\text{b.s.}} \left(\frac{w_0}{1 - w_0} - \frac{w_{\text{obj}}}{1 - w_{\text{obj}}}\right)
$$

$$
V_{\text{S-01}} = \frac{\dot{m}_{\text{H}_2\text{O,evap}} \cdot f_{\text{sd}}}{X_v}, \qquad D = \left(\frac{4 V_{\text{S-01}}}{\pi \cdot (L/D)}\right)^{1/3}, \qquad \dot{Q}_{\text{S-01}} = \frac{\dot{m}_{\text{H}_2\text{O,evap}} \cdot \lambda_{\text{vap}} \cdot 1,28}{3600} \cdot f_{\text{sd}}
$$

**Envolvente (B-2)** (`diseno_equipos.py`): $V = 256,3\text{ m}^3$, $D = 3,44\text{ m}$, $L = 27,5\text{ m}$.

### 1.6. Molinos secundarios: Martillos (`T-02` / `ML-01A`) y Cuchillas (`T-03` / `ML-01B`)
- **Entradas y salidas:**
  - **`T-02` (Martillos — B-1 y B-4):** recibe `C-02A` (y `C-01G` en B-1) + reciclo de gruesos `C-06A`; descarga `C-03A` hacia tornillo cerrado `J-01`.
  - **`T-03` (Cuchillas — B-2):** recibe `C-02B` + reciclo de gruesos `C-06B`; descarga `C-03B` vía `CT-02C` hacia `J-01`.
- **Ecuación de diseño — Ley de Bond** (`diseno_equipos.py`, líneas 814–840; *Perry Cap. 21; Mani et al., 2004*): con $P_{80} = 2.000\;\mu\text{m}$, $F_{80}$ en $\mu\text{m}$, $W_i \in \{195, 138, 242\}\text{ kWh/t}$ y $\eta_m = 0,85$:

$$
e_{\text{esp}} = 10 \, W_i \left(\frac{1}{\sqrt{P_{80}}} - \frac{1}{\sqrt{F_{80}}}\right), \qquad P_{\text{mol}} = \frac{\dot{m}_{\text{C-03}} \cdot e_{\text{esp}} \cdot f_{\text{sd}}}{\eta_m}
$$

**Envolvente** (`diseno_equipos.py`): `T-02` (B-4): 1.045,3 kW (`4+1` uds $\times$ 261 kW); `T-03` (B-2): 612,0 kW (`2+1` uds $\times$ 306 kW).

### 1.7. Tornillo sin fin (`J-01`), Tamiz rotativo (`TR-01`) y Tornillo de alimentación (`J-02`)
- **Entradas a `TR-01`:** `C-03` (descarga combinada de `J-01`, incluyendo fracción recirculada $r = 0,08$).
- **Salidas de `TR-01`:** `C-04` (biomasa tamizada $d \le 3,35\text{ mm}$, 17.301 kg b.s./h, enviada por tornillo cerrado `J-02` a `R-01`) y rechazos gruesos `C-06A` (a `T-02`) / `C-06B` (a `T-03`).
- **Ecuaciones de balance y área de cribado** (`diseno_equipos.py`): con carga específica $C_{\text{esp}} = 1,8\text{ t}/(\text{h}\cdot\text{m}^2)$ para hoja, $2,5$ para poda y $3,8$ para hueso:

$$
\dot{m}_{\text{C-03}} = \frac{\dot{m}_{\text{C-04}}}{1 - r}, \qquad \dot{m}_{\text{C-06}} = \frac{r}{1 - r}\,\dot{m}_{\text{C-04}}, \qquad A_{\text{criba}} = \frac{\dot{m}_{\text{C-03}} \cdot f_{\text{sd}}}{C_{\text{esp}}}
$$

**Envolvente (B-2)** (`diseno_equipos.py`): $A_{\text{criba}} = 13,1\text{ m}^2$, trommel $D = 1,6\text{ m}$, $L = 5,8\text{ m}$.

---

## Etapa 2 — Hidrólisis Ácida Diluida, Filtración WIS, Detoxificación y Línea C5

### 2.1. Reactor de hidrólisis ácida diluida (`R-01`)
- **Condiciones operativas** (`03_Ingenieria`, Sec. 2; `cinetica_y_destilacion.py`, líneas 60–87): $T = 128^{\circ}\text{C}$, $P = 2,5\text{ bar}$, $\tau = 60\text{ min}$, relación sólido/líquido $S/L = 33\,\%$ p/v ($\dot{m}_{\text{H}_2\text{O,tot}} = 3\,\dot{m}_{\text{b.s.}}$), dosificación $\text{H}_2\text{SO}_4 \approx 0,926\,\%$ s/b.s. (160,2 kg/h en `C-05` bombeado por `P-01`).
- **Entradas:** `C-04` (biomasa acondicionada) + `C-05` (disolución de $\text{H}_2\text{SO}_4$).
- **Salidas:** `C-07A` (*slurry* ácido caliente a 128 °C hacia `P-02` $\rightarrow$ `E-04`).
- **Reacciones químicas** (`03_Ingenieria`, `cinetica_y_destilacion.py`, `Memoria_ingenieria_y_mercado.md`):

$$
(\text{C}_5\text{H}_8\text{O}_4)_n + n\,\text{H}_2\text{O} \xrightarrow{\text{H}_2\text{SO}_4} n\,\text{C}_5\text{H}_{10}\text{O}_5 \qquad (X_{\text{xilano}} = 85\,\%,\; \text{factor } 150,13/132,11 = 1,136)
$$

$$
(\text{C}_6\text{H}_{10}\text{O}_5)_n + n\,\text{H}_2\text{O} \xrightarrow{\text{H}_2\text{SO}_4} n\,\text{C}_6\text{H}_{12}\text{O}_6 \qquad (X_{\text{galactano}} = 65\,\%,\; X_{\text{glucano}} = 5\,\%,\; \text{factor } 180,16/162,14 = 1,111)
$$

$$
\text{C}_5\text{H}_{10}\text{O}_5 \longrightarrow \text{C}_5\text{H}_4\text{O}_2\text{ (Furfural)} + 3\,\text{H}_2\text{O} \qquad (\text{factor } 96,08/150,13 = 0,64)
$$

- **Cinética consecutiva de Saeman y severidad combinada** (`cinetica_y_destilacion.py`, líneas 60–87; `13_Formulario`, Sec. 1.2; `generar_capitulo7_tex.py`, líneas 656–667; *Saeman, 1945; Romero-García et al., 2022*):
  - **Forma general de Arrhenius-Saeman** (*Saeman, 1945*): las constantes aparentes siguen $k_i = A_i\,C_{\text{H}_2\text{SO}_4}^{m_i}\exp(-E_{a,i}/(RT))$.
  - **Valores calibrados en el TFG a $T = 128^{\circ}\text{C}$ y $1\,\%$ $\text{H}_2\text{SO}_4$** (`cinetica_y_destilacion.py`, líneas 62–64): en el modelo del TFG se evalúan directamente a la temperatura fija de operación sin usar parámetros $(A_i, E_{a,i}, m_i)$ genéricos, con **$k_1 = 0,0316\text{ min}^{-1}$** (hidrólisis de xilano $\rightarrow X = 85,0\,\%$ a 60 min), **$k_2 = 0,0014\text{ min}^{-1}$** (degradación lenta a furfural) y concentración inicial equivalente **$C_{\text{xilano},0} = 68,0\text{ g/L}$** (en *slurry* $S/L = 1:3$).
  - **Ecuaciones diferenciales y factor de severidad combinado** (`cinetica_y_destilacion.py` + `13_Formulario`):

$$
\frac{dC_{\text{xilano}}}{dt} = -k_1 C_{\text{xilano}}, \qquad \frac{dC_{\text{xilosa}}}{dt} = 1,136\,k_1 C_{\text{xilano}} - k_2 C_{\text{xilosa}}, \qquad \frac{dC_{\text{furf}}}{dt} = 0,64\,k_2 C_{\text{xilosa}}
$$

$$
R_0 = t \cdot \exp\!\left(\frac{T - 100}{14,75}\right), \qquad \log_{10} R_0' = \log_{10} R_0 - \text{pH}
$$

- **Dimensionamiento y espesor ASME VIII Div. 1** (`diseno_equipos.py`; `13_Formulario`, Sec. 5): con factor de llenado $f_{\text{llenado}} = 0,80$:

$$
V_{\text{geom}} = \frac{Q_{v,\text{C-07A}} \cdot \tau \cdot f_{\text{sd}}}{f_{\text{llenado}}}, \qquad t_{\text{cil}} = \frac{P_d R_i}{S E - 0,6 P_d} + C_{\text{corr}}
$$

**Envolvente** (`diseno_equipos.py`): $94,1\text{ m}^3$ (`2+1` reactores $\times 47,0\text{ m}^3$, $D = 2,88\text{ m}$, $e = 6,0\text{ mm}$, AISI 316L / Alloy 20).

### 2.2. Enfriador de *slurry* ácido (`E-04`)
- **Entradas:** `C-07A` (128 °C) + agua de refrigeración ($25 \to 38^{\circ}\text{C}$).
- **Salidas:** `C-07B` (*slurry* enfriado a 50 °C hacia `F-01`, evitando flasheo violento y daño térmico a telas de PP).
- **Ecuaciones de diseño** (`diseno_equipos.py`; `13_Formulario`, Sec. 3): con $U = 480\text{ W}/(\text{m}^2\cdot\text{K})$ y $F_T = 0,90$:

$$
\dot{Q}_{\text{E-04}} = \dot{m}_{\text{C-07A}}\,c_p\,(128 - 50) \cdot f_{\text{sd}}, \qquad A_{\text{E-04}} = \frac{\dot{Q}_{\text{E-04}}}{U \cdot F_T \cdot \Delta T_{\text{lm}}}
$$

### 2.3. Filtro prensa de membrana (`F-01`)
- **Entradas:** `C-07B` (*slurry* ácido a 50 °C) + `C-46` (agua desmineralizada de lavado de torta en relación 2:1 p/p respecto a sólidos secos WIS).
- **Salidas:**
  - `C-08`: Torta sólida WIS lavada (50 % humedad: celulosa, hemicelulosa no hidrolizada y lignina insoluble, libre de ácido libre) hacia `P-03` $\rightarrow$ `R-02`.
  - `C-09`: Prehidrolizado líquido ácido C5 (agua, azúcares C5/C6, furfural, acético, $\text{H}_2\text{SO}_4$, pH 1,5–2,0) hacia `P-07` $\rightarrow$ `A-01`.
- **Ecuaciones de diseño** (`diseno_equipos.py`; `13_Formulario`, Sec. 2.2; *Perry Cap. 18*): con flujo específico de filtración de torta WIS $C_{\text{filt}} = 65\text{ kg}/(\text{h}\cdot\text{m}^2)$:

$$
\frac{t}{V} = \frac{\mu \alpha_c c}{2 A^2 \Delta P} V + \frac{\mu R_m}{A \Delta P}, \qquad A_{\text{F-01}} = \frac{\dot{m}_{\text{WIS,b.s.}} \cdot f_{\text{sd}}}{65}
$$

**Envolvente (B-2)** (`diseno_equipos.py`): $231,9\text{ m}^2$ (`2+1` filtros $\times 116\text{ m}^2$).

### 2.4. Columnas de adsorción con carbón activo (`A-01`, **antes de neutralizar**)
- **Entradas:** `C-09` (prehidrolizado ácido) + `C-45` (carbón activo granular fresco/regenerado vía `P-08`).
- **Salidas:** `C-09B` (hidrolizado detoxificado hacia `TN-01`, con retención del 92 % de inhibidores y pérdida de solo 4 % de azúcares, *Romero-García et al., 2022*) + `C-44` (carbón activo agotado cargado de furfural y fenoles, enviado por cinta `CT-03` a la caldera `Q-01`).
- **Ecuaciones de equilibrio de adsorción** (`13_Formulario`, Sec. 2.4): isotermas de Freundlich y Langmuir:

$$
q_e = K_F\,C_e^{1/n}, \qquad q_e = \frac{q_{\text{max}}\,K_L\,C_e}{1 + K_L\,C_e}
$$

*(Nota de proceso — `03_Ingenieria`, Sec. 2: se opera en medio ácido antes de `TN-01` para evitar precipitación de sales sobre los poros del carbón).*

### 2.5. Tanque de neutralización (`TN-01`) y Cristalizador (`CR-01`)
- **Entradas a `TN-01`:** `C-09B` (hidrolizado ácido detoxificado) + `C-22` (amoniaco anhidro $\text{NH}_3$, hasta 57,1 kg/h).
- **Reacción estequiométrica en `TN-01`** (`03_Ingenieria`, Sec. 2; `diseno_equipos.py`): con masas molares $M_{\text{NH}_3} = 17,031\text{ g/mol}$ y $M_{\text{H}_2\text{SO}_4} = 98,079\text{ g/mol}$:

$$
\text{H}_2\text{SO}_4 + 2\,\text{NH}_3 \longrightarrow (\text{NH}_4)_2\text{SO}_4, \qquad \dot{m}_{\text{NH}_3} = \dot{m}_{\text{H}_2\text{SO}_4} \cdot \frac{2 \times 17,031}{98,079}
$$

- **Corriente intermedia:** `C-09C` (licor neutralizado a pH 6,8 hacia `CR-01`).
- **Salidas de `CR-01`:** `C-20` (sulfato de amonio sólido fertilizante, recuperación ~88 % de la sal formada, límite de batería) + `C-10` (sustrato C5 limpio y neutralizado hacia `BF-01`).

### 2.6. Biorreactor de fermentación C5 (`BF-01`, *Escherichia coli* SL100)
- **Condiciones operativas:** $T = 37^{\circ}\text{C}$, pH 6,5–7,0, $\tau = 96\text{ h}$.
- **Entradas:** `C-10` (hidrolizado C5 limpio) + `C-32` (inóculo *E. coli* SL100).
- **Salidas:** `C-33` (vino fermentado C5, bombeado por `P-10` hacia el mezclador `M-02`) + venteo de $\text{CO}_2$ biogénico.
- **Reacción global de fermentación de pentosas (xilosa) y cinética Monod-Luong** (`cinetica_y_destilacion.py`, líneas 130–160; `13_Formulario`, Sec. 1.3; *Liu, 2020; Wyman, 2018*):
  - **Parámetros calibrados en el TFG** (`cinetica_y_destilacion.py`, línea 132): $\mu_{\text{max}} = 0,042\text{ h}^{-1}$, $K_S = 4,5\text{ g/L}$, $P_{\text{max}} = 35,0\text{ g/L}$, $m = 1,1$, $Y_{X/S} = 0,08$, $Y_{P/S} = 0,43\text{ kg EtOH/kg}$, $m_p = 0,055\text{ h}^{-1}$, $S_0 = 70,0\text{ g/L}$, $X_0 = 0,8\text{ g/L}$, conversión 90 %.

$$
3\,\text{C}_5\text{H}_{10}\text{O}_5 \xrightarrow{\text{E. coli SL100}} 5\,\text{C}_2\text{H}_5\text{OH} + 5\,\text{CO}_2
$$

$$
\mu = \mu_{\text{max}}\left(\frac{S}{K_S + S}\right)\left(1 - \frac{P}{P_{\text{max}}}\right)^m, \qquad V_{\text{BF-01}} = \frac{Q_{v,\text{C-10}} \cdot 96\text{ h} \cdot f_{\text{sd}}}{0,80}
$$

**Envolvente (B-1/B-4)** (`diseno_equipos.py`): $9.200,6\text{ m}^3$ (batería de tanques CSTR en serie/paralelo).

---

## Etapa 3 — Fraccionamiento Organosolv y Recuperación de Lignina y Disolvente

### 3.1. Mezclador de disolvente (`M-01`)
- **Entradas:** `C-41` (etanol recuperado de `Z-02` al 92 % p/p) + `C-42` (agua desmineralizada de reposición + *make-up* de etanol < 1 %).
- **Salidas:** `C-43` (disolvente hidroalcohólico 60 % p/p etanol / 40 % agua, relación 5:1 p/p sobre sólidos WIS secos, impulsado por bomba `P-22` a 18 bar hacia `R-02`).

### 3.2. Reactor Organosolv (`R-02`)
- **Condiciones operativas** (`cinetica_y_destilacion.py`, líneas 89–107; `generar_capitulo7_tex.py`, líneas 668–678; *Jafari-Gohargan et al., 2026; Padilla-Rascón et al., 2022*): $T = 180^{\circ}\text{C}$, $P = 18\text{ bar}$, $\tau = 60\text{ min}$, AISI 316L.
- **Entradas:** `C-08` (torta WIS de `F-01`) + `C-43` (disolvente etanol/agua 60/40).
- **Salidas:** `C-11` (*slurry* deslignificado presurizado hacia `P-04` $\rightarrow$ `V-101`).
- **Cinética bifásica de deslignificación y severidad** (`cinetica_y_destilacion.py`, líneas 90–95): con $\log_{10} R_0 = 4,13$, $k_{\text{bulk}} = 0,042\text{ min}^{-1}$ y $k_{\text{res}} = 0,0012\text{ min}^{-1}$ ($\eta_{\text{lignina}} = 48\,\%$ en B-1 y 40 % en B-2/B-4):

$$
\frac{L(t)}{L_0} = 0,45\,e^{-k_{\text{bulk}}\,t} + 0,55\,e^{-k_{\text{res}}\,t}
$$

- **Dimensionamiento y espesor ASME VIII Div. 1** (`diseno_equipos.py`): con $f_{\text{llenado}} = 0,80$ y $C_{\text{corr}} = 2,5\text{ mm}$:

$$
V_{\text{R-02}} = \frac{Q_{v,\text{C-11}} \cdot 1,0\text{ h} \cdot f_{\text{sd}}}{0,80}, \qquad t_{\text{cil}} = \frac{P_d R_i}{S E - 0,6 P_d} + 2,5\text{ mm}
$$

**Envolvente (B-2)** (`diseno_equipos.py`): $143,4\text{ m}^3$ (`3+1` reactores $\times 47,8\text{ m}^3$, $D = 2,73\text{ m}$, $e = 26,9\text{ mm}$).

### 3.3. Tambor separador Flash (`V-101`) y Condensador (`E-07`)
- **Entradas:** `C-11` (180 °C, 18 bar).
- **Salidas:**
  - `C-11V`: Vapores flash de cabeza (88 °C, 1,2 bar, ~25 % del etanol y 12 % del agua) condensados en `E-07` y enviados a `Z-02`.
  - `C-12`: Suspensión despresurizada de pulpa celulósica + licor negro (85 °C, 1,2 bar) hacia `P-05` $\rightarrow$ `F-02`.
- **Ecuaciones de equilibrio y diámetro (Rachford-Rice + Souders-Brown)** (`diseno_equipos.py`, líneas 930–936; `13_Formulario`, Sec. 2.1; *Towler & Sinnott*):

$$
\sum_{i=1}^{N_c} \frac{z_i (K_i - 1)}{1 + \psi(K_i - 1)} = 0, \qquad v_{\text{SB}} = K_{\text{SB}}\sqrt{\frac{\rho_L - \rho_V}{\rho_V}}, \qquad D_{\text{V-101}} = \sqrt{\frac{4 Q_V}{\pi (0,80\,v_{\text{SB}})}}
$$

**Envolvente (B-2)** (`diseno_equipos.py`): $V = 15,8\text{ m}^3$, $D = 1,79\text{ m}$, $H = 6,27\text{ m}$ ($v_{\text{SB}} = 1,89\text{ m/s}$).

### 3.4. Filtro de pulpa (`F-02`), Precipitador (`G-01`) y Centrífuga de lignina (`C-01`)
- **`F-02`:** recibe `C-12` (+ agua de lavado templada) y separa:
  - `C-14`: Pulpa celulósica lavada (20 % sólidos, 50 °C, libre de etanol inhibidor) hacia `P-11` $\rightarrow$ `R-03`.
  - `C-13`: Licor negro rico en lignina disuelta hacia `P-06` $\rightarrow$ `G-01`.
- **`G-01` (Tanque de precipitación):** recibe `C-13` + `C-16` (agua fría a 25 °C para reducir la concentración de etanol y precipitar la lignina Organosolv); descarga la suspensión `C-18` hacia `P-23` $\rightarrow$ `C-01`.
- **`C-01` (Centrífuga de lignina):** separa `C-19` (**Lignina técnica pura Organosolv** al 90 % b.s., hasta 2.414 kg/h, 9.847 t/año, límite de batería) y el sobrenadante hidroalcohólico `C-21` hacia `P-24` $\rightarrow$ `Z-02`.
- **Ecuación de escalado centrífugo (Factor Sigma)** (`13_Formulario`, Sec. 2.2):

$$
\frac{Q}{\Sigma} = 2 v_g = \frac{d_p^2 (\rho_s - \rho_L) g}{9 \mu}
$$

### 3.5. Columna recuperadora de etanol Organosolv (`Z-02`, con `E-08`, `P-25` y `E-09`)
- **Especificación** (`Memoria_ingenieria_y_mercado.md`, Sec. 5, Columna 4; *Jafari-Gohargan et al., 2026*): 26 etapas teóricas (33 reales con $E_o = 0,80$), alimentación en plato 16, $T \approx 60^{\circ}\text{C}$ cabeza, $P = 0,94\text{ bar}$, condensador total `E-08`, hervidor `E-09`.
- **Entradas:** `C-21` (sobrenadante de `C-01` vía `P-24`) + `C-11V` (vapores flash condensados en `E-07`).
- **Salidas:**
  - `C-41`: Destilado de etanol recuperado (92 % p/p, recuperación 99,2 % del etanol circulante), bombeado por `P-25` de vuelta a `M-01`.
  - `C-21B`: Fondos acuosos agotados (< 0,1 % etanol, 98 °C) hacia `DA-01`.
- **Ecuaciones de diseño** (`cinetica_y_destilacion.py`; `generar_capitulo7_tex.py`, líneas 709–724; *McCabe, Smith & Harriott, 2007; Seader & Henley, 2011*): Fenske–Underwood–Gilliland + inundación de Fair ($R = 1,6$).

**Envolvente (B-2)** (`diseno_equipos.py`): 2 trenes de $D = 3,48\text{ m}$, $H = 21,7\text{ m}$.

---

## Etapa 4 — Presacarificación Enzimática (`R-03`) y Fermentación SSF C6 (`BF-02`)

### 4.1. Reactor de presacarificación enzimática (`R-03`) y Enfriador (`E-03`)
- **Condiciones en `R-03`:** $T = 50^{\circ}\text{C}$, pH 4,8, $\tau = 4\text{ h}$, carga enzimática *Cellic CTec2* (40 FPU/g).
- **Entradas:** `C-14` (pulpa celulósica lavada) + `C-15` (cóctel enzimático *Cellic CTec2*).
- **Salidas:** `C-39A` (*slurry* presacarificado al 65 % de hidrólisis de glucano) impulsado por `P-12` a través del enfriador **`E-03` ($50 \to 35^{\circ}\text{C}$)** hacia `BF-02`.
- **Reacción y modelo cinético-difusional de Chrastil** (`Memoria_ingenieria_y_mercado.md`, Sec. 4.1; `cinetica_y_destilacion.py`, líneas 109–127; *Chrastil, 1988; Cuevas et al.; Liu, 2020*):
  - **Parámetros calibrados en el TFG** (`cinetica_y_destilacion.py`, líneas 110–112): $P_\infty = 135,0\text{ g/L}$ (al 20 % sólidos), $k_E C_{E0} = 0,0046\text{ min}^{-1}$, $n = 0,68$ ($t = 240\text{ min}$). En `Memoria_ingenieria_y_mercado.md` (Sec. 4.1) el rango general de *Cuevas et al.* es $k_E \in [0,16;\,0,41]\times 10^{-3}\text{ dm}^3/(\text{g}\cdot\text{min})$, $n \in [0,22;\,1,00]$.

$$
(\text{C}_6\text{H}_{10}\text{O}_5)_n + n\,\text{H}_2\text{O} \xrightarrow{\text{Cellic CTec2}} n\,\text{C}_6\text{H}_{12}\text{O}_6
$$

$$
P(t) = P_\infty \left[1 - \exp(-k_E\,C_{E0}\,t)\right]^n
$$

**Envolvente (B-2)** (`diseno_equipos.py`): $323,7\text{ m}^3$ (`2` tanques $\times 162\text{ m}^3$, $D = 4,54\text{ m}$).

### 4.2. Biorreactor SSF de hexosas (`BF-02`, *Saccharomyces cerevisiae*)
- **Condiciones operativas:** $T = 35^{\circ}\text{C}$, pH 4,8, $\tau = 48\text{ h}$.
- **Entradas:** `C-39A` (enfriada a 35 °C en `E-03`) + `C-37` (tampón citrato sódico) + `C-38` (inóculo *S. cerevisiae* Ethanol Red).
- **Salidas:** `C-39B` (caldo SSF fermentado bruto hacia `P-13` $\rightarrow$ `CF-01`) + venteo de $\text{CO}_2$.
- **Reacción global de fermentación de hexosas y parámetros Monod-Luong** (`cinetica_y_destilacion.py`, línea 133; *Liu, 2020; Wyman, 2018*):
  - **Parámetros calibrados en el TFG:** $\mu_{\text{max}} = 0,085\text{ h}^{-1}$, $K_S = 3,0\text{ g/L}$, $P_{\text{max}} = 85,0\text{ g/L}$, $m = 1,2$, $Y_{X/S} = 0,09$, $Y_{P/S} = 0,47\text{ kg EtOH/kg}$, $m_p = 0,145\text{ h}^{-1}$, $S_0 = 130,0\text{ g/L}$, $X_0 = 1,0\text{ g/L}$ (hidrólisis acumulada 88 %, conversión de azúcares 92 %).

$$
\text{C}_6\text{H}_{12}\text{O}_6 \xrightarrow{\text{S. cerevisiae}} 2\,\text{C}_2\text{H}_5\text{OH} + 2\,\text{CO}_2
$$

**Envolvente (B-2)** (`diseno_equipos.py`): $3.921,7\text{ m}^3$ (batería de biorreactores sanitarios AISI 316L).

### 4.3. Decanter centrífugo de lignina pre-destilación (`CF-01`) y Secador de torta (`S-02`)
- **Entradas a `CF-01`:** `C-39B` (caldo SSF con lignina residual insoluble y levadura).
- **Salidas de `CF-01`:**
  - `C-39L`: Vino C6 clarificado libre de sólidos insolubles hacia el mezclador **`M-02`**.
  - `C-39S`: Torta sólida de lignina residual + levadura (~50 % hum., hasta 15.278 kg/h) hacia el secador **`S-02`** y combustión en la caldera **`Q-01`**.
- **Dimensionamiento** (`diseno_equipos.py`): `2+1` decanters centrífugos ($3.000 \times g$, Dúplex) $\times 31,2\text{ m}^3/\text{h}$ (envolvente B-2: $62,3\text{ m}^3/\text{h}$).

---

## Etapa 5 — Mezclado de Vinos (`M-02`), Destilación (`Z-01`) y Deshidratación (`A-03A/B`)

### 5.1. Mezclador previo de vinos (`M-02`)
- **Entradas:** `C-39L` (vino C6 clarificado de `CF-01`, 35 °C) + `C-33` (vino C5 de `BF-01`, 37 °C).
- **Salida:** `C-39M` (corriente única homogeneizada hacia la etapa de alimentación `F` de la columna `Z-01`).
- **Balance:** $\dot{m}_{\text{C-39M}} = \dot{m}_{\text{C-39L}} + \dot{m}_{\text{C-33}}$ (homogeneiza ciclos de 96 h y 48 h).

### 5.2. Columna rectificadora de bioetanol (`Z-01`, con `E-01`, `TKR-01`, `P-14`, `D-01`, `E-05`, `P-16`, `E-06`)
- **Condiciones operativas** (`03_Ingenieria`, Sec. 2; `cinetica_y_destilacion.py`, líneas 32–42; `generar_capitulo7_tex.py`, líneas 709–724): $P = 1\text{ atm}$, $T_{\text{cab}} = 78,2^{\circ}\text{C}$, $T_{\text{fon}} = 102^{\circ}\text{C}$, 30 etapas teóricas (38 platos reales con $E_o = 0,80$, $R = 2,8$), hervidor termosifón **`E-05`** con vapor LP (3 bar), condensador **`E-01`** y tanque de reflujo **`TKR-01`**.
- **Entradas:** `C-39M` (plato de alimentación `F`) + `C-34R` (regenerado hidroalcohólico recirculado desde `A-03A/B`).
- **Salidas:**
  - `C-34`: Destilado azeotrópico de cabeza (~93 % p/p etanol, 78,2 °C) hacia `A-03A/B`.
  - `C-36`: Vinazas de fondo (102 °C, alta DQO), bombeadas por `P-16` y enfriadas a 37 °C en **`E-06`** hacia `DA-01`.
- **Envolvente (B-2)** (`diseno_equipos.py`): $D = 2,58\text{ m}$, $H = 24,4\text{ m}$ ($127,3\text{ m}^3$).

### 5.3. Tamices moleculares PSA de Zeolita 3A (`A-03A` y `A-03B`, operación cíclica alternante)
- **Entradas:** `C-34` (etanol azeotrópico al 93 % p/p).
- **Salidas:**
  - `C-40`: **Bioetanol 2G anhidro** (> 99,5 % p/p, $\text{H}_2\text{O} < 0,3\,\%$, norma UNE-EN 15376; $Q_{\text{max}} = 2.523\text{ kg/h}$, 15.672 t/año, límite de batería).
  - `C-34R`: Purga de regeneración por vacío (~12 % del etanol alimentado arrastrando el 7 % de agua adsorbida) recirculada a platos superiores de `Z-01`.
- **Principio y dimensionamiento** (`diseno_equipos.py`; `13_Formulario`, Sec. 2.4): dos lechos sólidos idénticos en paralelo que alternan ciclos de adsorción a 3 bar y regeneración al vacío con $t_{\text{ciclo}} = 0,25\text{ h}$, $q_{\text{util}} = 0,08$ y $\eta_{\text{lecho}} = 0,75$:

$$
m_{\text{zeolita}} = \frac{\dot{m}_{\text{H}_2\text{O,ads}} \cdot t_{\text{ciclo}}}{q_{\text{util}} \cdot \eta_{\text{lecho}}}
$$

**Envolvente (B-2)** (`diseno_equipos.py`): 2 lechos cíclicos (`1+1`) $\times 4,61\text{ m}^3$ (2.654 kg zeolita/lecho).

---

## Etapa 6 — Cierre Circular: Digestión Anaerobia (`DA-01`), Upgrading (`A-02A/B`) y Cogeneración (`Q-01`)

### 6.1. Digestor anaerobio UASB (`DA-01`) y Deshidratador centrífugo (`CF-02`)
- **Condiciones operativas** (`diseno_equipos.py`; `13_Formulario`, Sec. 1.4): régimen mesófilo $T = 37^{\circ}\text{C}$, $\text{OLR} = 12\text{ kg DQO}/(\text{m}^3\cdot\text{d})$, $\text{DQO}_{\text{ent}} \approx 42\text{ g/L}$.
- **Entradas a `DA-01`:** `C-36` (vinazas enfriadas en `E-06`) + `C-21B` (fondos acuosos de `Z-02`).
- **Salidas de `DA-01`:**
  - `C-27`: **Biogás bruto** (~60 % $\text{CH}_4$, 40 % $\text{CO}_2$, 37 °C, hasta 5.241,9 $\text{m}^3/\text{h}$) hacia el compresor **`K-01`** ($1 \to 10\text{ bar}$) y `A-02A`.
  - `C-25`: Lodos digeridos (bombeados por `P-20` hacia `CF-02`).
- **Salidas de `CF-02`:** `C-26` (**Biofertilizante sólido** N/P/K, hasta 751 kg/h, 5.173 t/año, límite de batería) + `C-47` (agua clarificada bombeada por `P-21` a reutilización/EDARI).
- **Ecuaciones de diseño** (`diseno_equipos.py`, línea 1030; `13_Formulario`, Sec. 1.4):

$$
V_{\text{DA-01}} = \frac{Q_{\text{efl}} \cdot \text{DQO}}{\text{OLR} \cdot 0,85}, \qquad Q_{\text{CH}_4} = 0,35\,\frac{\text{Nm}^3\text{ CH}_4}{\text{kg DQO}_{\text{elim}}} \cdot \eta_{\text{DQO}} \cdot Q_{\text{efl}} \cdot \text{DQO}
$$

**Envolvente (B-2)** (`diseno_equipos.py`): $16.647\text{ m}^3$ (`7` reactores $\times 2.378\text{ m}^3$, $D = 19,5\text{ m}$, $H = 8,0\text{ m}$).

### 6.2. Unidad continua de *Water Scrubbing*: Absorbedor (`A-02A`) + Desorbedor (`A-02B`)
- **Diferencia clave frente a `A-03A/B`:** Operación **gas-líquido continua en serie (lazo cerrado)**, NO alternante:
  - **`A-02A` (Columna 5, Absorbedor a 10 bar, 20 °C, 11 etapas):** recibe `C-27` (biogás comprimido en `K-01`) por el fondo y agua fría (`C-28` reposición + `C-28B` regenerada) por cabeza. Saca por cabeza **`C-31` (Biometano > 96 % $\text{CH}_4$)** hacia `Q-01` y por fondo **`C-28A` (agua rica en $\text{CO}_2$)** hacia `A-02B`.
  - **`A-02B` (Columna 6, Desorbedor / *Stripper* a 1 bar, 20 °C, 6 etapas):** recibe `C-28A` por cabeza y **`C-29` (aire de *stripping* impulsado por soplante `K-02`)** por el fondo. Saca por cabeza **`C-30` ($\text{CO}_2$ biogénico)** y por fondo **`C-28B` (agua regenerada)** bombeada de vuelta a 10 bar mediante **`P-26`** hacia `A-02A`.
- **Ecuación de diseño (altura de relleno)** (`13_Formulario`, Sec. 2.3):

$$
Z = H_{OG} \cdot N_{OG} = H_{OG} \int_{y_2}^{y_1} \frac{\mathrm{d}y}{y - y^*}
$$

### 6.3. Caldera mixta de biomasa/lignina y biogás con cogeneración (`Q-01`)
- **Entradas combustibles:** `C-39S` (torta de lignina residual de `CF-01` secada en `S-02`) + `C-31` (biometano depurado de `A-02A`) + `C-44` (carbón activo agotado con furfural de `A-01` vía `CT-03`).
- **Productos energéticos** (`13_Formulario`, Sec. 3; `03_Ingenieria`, Sec. 2): vapor de alta presión HP (25 bar, hasta 119,43 t/h pico) a turbina de contrapresión ($\dot{W}_e = \dot{m}_v (h_{\text{ent}} - h_{\text{sal},s})\,\eta_{\text{iso}}\eta_{\text{mec}}\eta_{\text{gen}}$) con extracción de vapor LP (2,5–3 bar) para `R-01`, `R-02`, `E-05` (`Z-01`) y `E-09` (`Z-02`).
- **Servicios auxiliares futuros (depósitos y refrigeración):**
  - **Depósito de agua caliente / condensados + desgasificador:** ubicado junto a `Q-01` para retornar > 85 % de condensados limpios.
  - **Torre de refrigeración en circuito cerrado (`CTW-01`) + balsa/depósito de agua fría:** imprescindible para evacuar las cargas de `E-01`, `E-03`, `E-04`, `E-06`, `E-07`, `E-08` y camisas de fermentadores respetando el límite de captación de red de Loja (12 L/s).

---

## Anexo — Tabla Maestra de Corrientes (`C-01A` a `C-49`) Sincronizada con `MPRE`

| Corriente | Origen → Destino | Fase | Componentes presentes (base de la tabla de corrientes en `MPRE`) |
| :---: | :--- | :---: | :--- |
| **`C-01A`** | Límite batería (B-1) → `CT-01A` → `I-01` | S | Hueso de aceituna, Agua (8 %), Metales férricos |
| **`C-01B`** | Límite batería (B-2) → `CT-01B` → `CL-01` | S | Hoja de olivo, Agua (40 %), Piedras/tierra, Metales férricos |
| **`C-01C`** | Límite batería (B-4) → `CT-01C` → `AS-01` | S | Madera de poda, Agua (20 %), Metales férricos |
| **`C-01D`** | `CL-01` → `I-01` | S | Hoja de olivo, Agua (40 %), Metales férricos |
| **`C-01E`** | `AS-01` → `I-01` | S | Madera de poda (astilla), Agua (20 %), Metales férricos |
| **`C-01F`** | `I-01` → `CT-02A` → `S-01` | S | Biomasa sin metales (Hueso/Hoja/Poda), Agua |
| **`C-01G`** | Bypass `S-01` (B-1) → `CT-02B` | S | Hueso de aceituna, Agua (8 %) |
| **`C-02A`** | `S-01` → `CT-02B` → `T-02` | S | Madera de poda / Hueso seco (8 %), Agua |
| **`C-02B`** | `S-01` → `T-03` | S | Hoja de olivo seca (8 %), Agua |
| **`C-03A`** | `T-02` → `J-01` | S | Hueso / Madera molida, Agua |
| **`C-03B`** | `T-03` → `CT-02C` → `J-01` | S | Hoja molida, Agua |
| **`C-03`** | `J-01` → `TR-01` | S | Biomasa molida, Agua |
| **`C-04`** | `TR-01` → `J-02` → `R-01` | S | Biomasa tamizada (≤ 3,35 mm), Agua |
| **`C-05`** | Límite batería → `P-01` → `R-01` | L | Agua, $\text{H}_2\text{SO}_4$ |
| **`C-06A`** | `TR-01` → `T-02` | S | Gruesos Hueso / Poda, Agua |
| **`C-06B`** | `TR-01` → `T-03` | S | Gruesos Hoja, Agua |
| **`C-07A`** | `R-01` → `P-02` → `E-04` | S+L | Agua, Biomasa WIS, Azúcares, Furfural/inhib., $\text{H}_2\text{SO}_4$ |
| **`C-07B`** | `E-04` → `F-01` | S+L | Agua, Biomasa WIS, Azúcares, Furfural/inhib., $\text{H}_2\text{SO}_4$ |
| **`C-08`** | `F-01` → `P-03` → `R-02` | S | Agua (50 %), Celulosa, Lignina, Hemicelulosa residual |
| **`C-09`** | `F-01` → `P-07` → `A-01` | L | Agua, Azúcares C5/C6, Furfural/inhib., $\text{H}_2\text{SO}_4$ |
| **`C-09B`** | `A-01` → `TN-01` | L | Agua, Azúcares C5/C6, $\text{H}_2\text{SO}_4$ |
| **`C-09C`** | `TN-01` → `CR-01` | S+L | Agua, Azúcares C5/C6, $(\text{NH}_4)_2\text{SO}_4$ |
| **`C-10`** | `CR-01` → `BF-01` | L | Agua, Azúcares C5/C6, $(\text{NH}_4)_2\text{SO}_4$ (trazas) |
| **`C-11`** | `R-02` → `P-04` → `V-101` | S+L | Agua, Etanol, Celulosa, Lignina |
| **`C-11V`** | `V-101` → `E-07` → `Z-02` | V→L | Agua, Etanol |
| **`C-12`** | `V-101` → `P-05` → `F-02` | S+L | Agua, Etanol, Celulosa, Lignina |
| **`C-13`** | `F-02` → `P-06` → `G-01` | L | Agua, Etanol, Lignina disuelta |
| **`C-14`** | `F-02` → `P-11` → `R-03` | S+L | Agua, Celulosa, Lignina residual |
| **`C-15`** | Límite batería → `R-03` | L | Agua, *Cellic CTec2* |
| **`C-16`** | Límite batería → `G-01` | L | Agua |
| **`C-18`** | `G-01` → `P-23` → `C-01` | S+L | Agua, Etanol, Lignina precipitada |
| **`C-19`** | `C-01` → Límite batería | S | Lignina pura (90 %), Agua (10 %) |
| **`C-20`** | `CR-01` → Límite batería | S | Sulfato de amonio $(\text{NH}_4)_2\text{SO}_4$ |
| **`C-21`** | `C-01` → `P-24` → `Z-02` | L | Agua, Etanol |
| **`C-21B`** | `Z-02` → `DA-01` | L | Agua, Etanol (< 0,1 %) |
| **`C-22`** | Límite batería → `TN-01` | G/L | Amoniaco ($\text{NH}_3$) |
| **`C-25`** | `DA-01` → `P-20` → `CF-02` | S+L | Agua, Biofertilizante/lodos, Sales |
| **`C-26`** | `CF-02` → Límite batería | S | Biofertilizante sólido, Agua |
| **`C-27`** | `DA-01` → `K-01` → `A-02A` | G | Biometano ($\text{CH}_4$), $\text{CO}_2$, Agua |
| **`C-28`** | Límite batería → `A-02A` | L | Agua |
| **`C-28A`** | `A-02A` → `A-02B` | L | Agua, $\text{CO}_2$ |
| **`C-28B`** | `A-02B` → `P-26` → `A-02A` | L | Agua |
| **`C-29`** | Límite batería → `K-02` → `A-02B` | G | Aire |
| **`C-30`** | `A-02B` → Límite batería | G | $\text{CO}_2$, Aire |
| **`C-31`** | `A-02A` → `Q-01` | G | Biometano ($\text{CH}_4$) |
| **`C-32`** | Límite batería → `BF-01` | L+S | Agua, *E. coli* SL100 |
| **`C-33`** | `BF-01` → `P-10` → `M-02` | L | Agua, Etanol, Azúcares, *E. coli*, Sales |
| **`C-34`** | `Z-01` → `TKR-01`/`D-01` → `A-03A/B` | V/L | Etanol (93 %), Agua (7 %) |
| **`C-34R`** | `A-03A/B` → `Z-01` | L | Etanol (60 %), Agua (40 %) |
| **`C-36`** | `Z-01` → `P-16` → `E-06` → `DA-01` | L | Agua, Azúcares, Sales, Inhibidores, Biomasa |
| **`C-37`** | Límite batería → `BF-02` | L | Agua, Citrato de sodio |
| **`C-38`** | Límite batería → `BF-02` | L+S | Agua, *S. cerevisiae* |
| **`C-39A`** | `R-03` → `P-12` → `E-03` → `BF-02` | S+L | Agua, Azúcares, Celulosa, Lignina, *Cellic CTec2* |
| **`C-39B`** | `BF-02` → `P-13` → `CF-01` | S+L | Agua, Etanol, Lignina, Celulosa, *S. cerevisiae*, Citrato |
| **`C-39S`** | `CF-01` → `S-02` → `Q-01` | S | Agua, Lignina residual, Celulosa, *S. cerevisiae* |
| **`C-39L`** | `CF-01` → `M-02` | L | Agua, Etanol, Azúcares, Citrato |
| **`C-39M`** | `M-02` → `Z-01` (etapa F) | L | Agua, Etanol, Azúcares, Sales, *E. coli*, Citrato |
| **`C-40`** | `A-03A/B` → Límite batería | L | Etanol (> 99,5 %), Agua (< 0,3 %) |
| **`C-41`** | `Z-02` → `E-08`/`P-25` → `M-01` | L | Etanol (92 %), Agua (8 %) |
| **`C-42`** | Límite batería → `M-01` | L | Agua |
| **`C-43`** | `M-01` → `P-22` → `R-02` | L | Etanol (60 %), Agua (40 %) |
| **`C-44`** | `A-01` → `CT-03` → `Q-01` | S | Carbón activo, Furfural/inhibidores |
| **`C-45`** | Límite batería → `P-08` → `A-01` | S | Carbón activo |
| **`C-46`** | Límite batería → `F-01` | L | Agua |
| **`C-47`** | `CF-02` → `P-21` → Límite batería | L | Agua, Sales |
| **`C-48`** | `I-01` → Límite batería | S | Metales férricos |
| **`C-49`** | `CL-01` → Límite batería | S | Piedras / tierra |
