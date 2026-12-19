---
tipo: ingenieria_proceso
area: simulacion_balances
estado: verificado
actualizado: 2026-12-13
fuentes:
  - Jafari-Gohargan et al. (2026), Fuel 407, 137530
  - Humbird et al. (2011), NREL/TP-5100-47764
  - Wooley & Putsche (1996), NREL/TP-425-20685
  - Padilla-Rascón et al. (2022), Ind. Crops Prod. 187, 115157
  - Romero-García et al. (2022), Renewable Energy 194, 1174-1183
---

# 17. Parámetros, Ecuaciones y Modelos de Simulación Extraídos de la Bibliografía Base

> **Propósito:** Reunir en un único manual técnico auditable **todos los parámetros operativos, reacciones químicas, conversiones, especificaciones de columnas y paquetes termodinámicos** empleados en las fuentes primarias del TFG, listos para programar el bloque en **Python** (`diseno_equipos.py` / `ver_calculos_tfg.py` / `tfg.db`) y configurar el bloque en **ChemCAD** (Apartado 5.3 y Anexos 7.1–7.2). Todos los valores han sido verificados directamente sobre los PDFs alojados en `TFG/Articulos/`.
>
> **Enlaces de trazabilidad:** [00_INDICE_SEGUNDO_CEREBRO.md](00_INDICE_SEGUNDO_CEREBRO.md) · [16_Futuras_Mejoras_y_Feedback_Docente.md](16_Futuras_Mejoras_y_Feedback_Docente.md) · [18_Trazabilidad_Scripts_Tomo1.md](18_Trazabilidad_Scripts_Tomo1.md)

---

## 1. Paquete Termodinámico y Base de Propiedades

| Aspecto | Especificación de Referencia | Fuente Verificada |
| :--- | :--- | :--- |
| **Modelo fase líquida** | **NRTL** (*Non-Random Two-Liquid*) para sistemas polares no ideales agua–etanol–ácidos orgánicos–furfural | `Jafari-Gohargan2026` (Sec. 2.4, pág. 5) |
| **Modelo fase vapor** | **SRK** (*Soave-Redlich-Kwong*) para equilibrio gas-líquido a presión ($\text{CO}_2$, $\text{CH}_4$, vapor) | `Jafari-Gohargan2026` (Sec. 2.4, pág. 5) |
| **Propiedades de sólidos lignocelulósicos** | Base **NREL INHSPCD** ($M$, $\rho_s$, $C_{p,s}(T)$, $\Delta H_{f,s}^\circ$ para glucano, xilano, lignina, enzima, biomasa) | `Wooley & Putsche (1996)` (Apéndice D pág. 29 y E pág. 31; tablas ya copiadas en [16_Futuras_Mejoras_y_Feedback_Docente.md](16_Futuras_Mejoras_y_Feedback_Docente.md)) |
| **Software de referencia** | Aspen Plus v11 (`NRTL` + `SRK` + NREL); en nuestro TFG: **Python** (sólidos/bioquímica) + **ChemCAD** (`NRTL`/`SRK` en separaciones VLE) | `Jafari-Gohargan2026` (pág. 5) |

---

## 2. Hidrólisis Ácida Diluida (`R-01`)

### 2.1. Condiciones operativas experimentales en biomasa del olivar
- **Fuente:** `Padilla-Rascón et al. (2022)` (Sec. 2.1, pág. 3) y `Romero-García et al. (2022)` (Sec. 2.2.1, pág. 2).
- **Temperatura:** 128 °C (P ≈ 2,5 bar, sobre presión de saturación).
- **Tiempo de residencia:** 60 min.
- **Relación sólido/líquido:** 33 % (p/v).
- **Dosis de catalizador:** 10,5 g H₂SO₄ / 100 g b.s.
- **Granulometría de entrada:** 1,0–3,35 mm; humedad de recepción del hueso 8 %.
- **Lavado de torta (`F-01`):** filtración a vacío/membrana y lavado de la torta sólida (`WIS`) con agua desmineralizada en proporción **2:1 p/p** respecto a la torta (`Romero-García 2022`, pág. 2–3).

### 2.2. Estequiometría y conversiones de simulación (Modelo NREL)
- **Fuente:** `Humbird et al. (2011)` (Tabla 5 pág. 21 y Tabla 6 pág. 22; base NREL a 158 °C, 5,5 atm, 30 % sólidos, 18–22,1 mg H₂SO₄/g b.s.):

| Reacción química en pretratamiento ácido | Reactivo limitante | Conversión fraccional | Observaciones |
| :--- | :--- | :---: | :--- |
| $(\text{Glucano})_n + n\,\text{H}_2\text{O} \to n\,\text{Glucosa}$ | Glucano | `9,9 %` | Celulosa amorfa / cadenas laterales |
| $(\text{Glucano})_n + n\,\text{H}_2\text{O} \to n\,\text{Oligomero glucosa}$ | Glucano | `0,3 %` | Soluble no fermentable |
| $(\text{Glucano})_n \to n\,\text{HMF} + 2n\,\text{H}_2\text{O}$ | Glucano | `0,3 %` | Inhibidor de fermentación |
| $(\text{Xilano})_n + n\,\text{H}_2\text{O} \to n\,\text{Xilosa}$ | Xilano | `90,0 %` | Galactano/arabinano usan igual conversión |
| $(\text{Xilano})_n + m\,\text{H}_2\text{O} \to m\,\text{Oligomero xilosa}$ | Xilano | `2,4 %` | Soluble no fermentable |
| $(\text{Xilano})_n \to n\,\text{Furfural} + 2n\,\text{H}_2\text{O}$ | Xilano | `5,0 %` | Principal inhibidor C5 |
| $\text{Acetato} \to \text{Acido acetico}$ | Grupos acetilo | `100,0 %` | Libera ácido acético al hidrolizado |
| $(\text{Lignina})_n \to n\,\text{Lignina soluble}$ | Lignina | `5,0 %` | Fracción ácido-soluble (ASL) |

---

## 3. Fraccionamiento Organosolv (`R-02`) y Recuperación de Lignina (`V-101`, `F-02`, `G-01`, `C-01`)

### 3.1. Condiciones operativas de referencia
| Parámetro | `Jafari-Gohargan (2026)` (Escenarios B, pp. 3–5) | `Padilla-Rascón (2022)` (Sec. 2.2–2.3, pág. 3) |
| :--- | :--- | :--- |
| **Sustrato de entrada** | Biomasa de olivar seca (`B-1`, `B-2`, `B-4`) | Sólido prehidrolizado ácido (`OS-A`) |
| **Disolvente** | Etanol/agua **75 % v/v** | Etanol/agua **50:50 p/p** |
| **Relación sólido/líquido** | **1:8** | **16,7 %** (≈ 1:6) |
| **Temperatura y tiempo** | **180 °C**, **60 min** | **190 °C**, **30 min** (óptimo) |
| **Catalizador ácido** | **1 % H₂SO₄** (Escenarios B) | 0, 50 ó 100 mM H₂SO₄ |
| **Despresurización / Enfriamiento** | Tambor *flash* bifásico (`V-101`, retira volátiles) | Enfriamiento rápido a 50 °C + filtración a vacío |
| **Lavado de pulpa celulósica** | Filtro + **2 trenes de 4 etapas en contracorriente** con etanol 75 % y agua | 1 vol. etanol/agua + 2 vol. agua destilada |
| **Deslignificación alcanzada** | ≈ 48 % | ≈ 50 % (hasta 52,5 %) |
| **Precipitación de lignina** | Dilución con agua en tanque sedimentador (`G-01`) → lignina **90 % pureza** (10 % hum.) | Dilución **agua:licor 4:1 p/p**, 30 °C, 2 h + centrifugación 6.000 rpm, 20 min |

### 3.2. Ecuaciones de rendimiento de deslignificación y lignina (`Padilla-Rascón 2022`, Ec. 1–3, pág. 3)
$$
\text{Rendimiento de deslignificacion } (\%) = 100 - \frac{\text{Rendimiento solido Organosolv } (\%) \cdot \text{AIL}_{\text{OS-A-O}}}{\text{AIL}_{\text{OS-A}}}
$$

$$
\text{Rendimiento de lignina precipitada } (\%) = \frac{\text{AIL precipitada}_{\text{OS-A-O}}}{\text{AIL}_{\text{OS-A}}} \times 100
$$

$$
\text{Recuperacion global de lignina } (\%) = \frac{\text{AIL}_{\text{OS-A-O}} + \text{AIL precipitada} + \text{Fenoles totales}}{\text{AIL}_{\text{OS-A}}} \times 100
$$

---

## 4. Detoxificación (`A-01`) y Neutralización (`TN-01`, `CR-01`)

- **Detoxificación con carbón activo (`A-01`)** (`Romero-García 2022`, Sec. 2.2.2 y 3.1, pp. 3–4):
  - **Objetivo:** reducir el furfural por debajo del umbral inhibitorio de **1 g/L** (el prehidrolizado bruto parte de ≈ 2,5 g/L de furfural y 14,9 g/L de ácido acético).
  - **Eficiencia de retención:** **~90 % de eliminación de furfural**, pérdida prácticamente nula de azúcares, y solo ~5 % de reducción de ácido acético (tolerado y asimilado como fuente de carbono por *E. coli* SL100).
  - **Evaporación parcial opcional (`EV-01`):** concentración a 45 °C tras ajustar pH 3 para eliminar volátiles remanentes antes de neutralizar.
- **Neutralización con amoniaco anhidro (`TN-01` / `CR-01`)** (`Jafari-Gohargan 2026`, Sec. 2.2.1 pág. 5; `Humbird 2011`, pp. 25 y 50):
  - **Reacción estequiométrica (conversión `100 %`):**

$$
\text{H}_2\text{SO}_4 + 2\,\text{NH}_3 \longrightarrow (\text{NH}_4)_2\text{SO}_4
$$

  - **Justificación técnica (`Humbird 2011`, pág. 25 y 50):** sustituye al *overliming* con cal ($\text{Ca(OH)}_2$) para evitar pérdidas de azúcares por degradación alcalina y la generación de yeso residual ($\text{CaSO}_4\cdot 2\text{H}_2\text{O}$). El sulfato amónico cristalizado en `CR-01` se comercializa como biofertilizante agrícola.

---

## 5. Hidrólisis Enzimática, Fermentación C5 (`BF-01`) y PSSF C6 (`R-03`, `E-03`, `BF-02`)

### 5.1. Parámetros operativos comparados
| Etapa / Parámetro | `Jafari-Gohargan (2026)` (pág. 4) | `Padilla-Rascón (2022)` / `Romero-García (2022)` (pp. 3–4) | `Humbird et al. (2011)` (Tablas 8, 10 y 13, pp. 28–31) |
| :--- | :--- | :--- | :--- |
| **Carga de sólidos (WIS)** | Slurry pretratado lavado | 15–20 % p/p WIS | 20 % sólidos totales (10,6 % insolubles) |
| **Enzima y dosis** | *Cellic CTec2* (Novozymes) | *Cellic CTec2* (15–40 FPU/g b.s.; 200 FPU/mL, 260 mg prot./mL) + 10 % β-glucosidasa | Celulasa: **20 mg proteína/g celulosa** |
| **Presacarificación (`R-03`)** | **45 °C**, **24 h** | **50 °C**, **4 h**, pH 4,8 (citrato 0,05 M) | **48 °C**, 84 h totales (±5 °C crítico) |
| **Salto térmico (`E-03`)** | 45 → 37 °C | 50 → 35 °C | 48 → 32 °C |
| **Fermentación C6 (`BF-02`)** | *S. cerevisiae* CCUG 53310, **37 °C**, **72 h** | *S. cerevisiae* Ethanol Red (0,25–1,0 g/L), **35 °C**, **48–72 h** | *Z. mobilis* recomb., 32 °C, 36 h, inóculo 10 % v/v |
| **Fermentación C5 (`BF-01`)** | Integrada | *E. coli* SL100, **37 °C**, **pH 6,5**, medio AM1 + 1,5 mM Na₂S₂O₅ (rendimiento > 80 %) | Co-fermentación en el mismo tren |

### 5.2. Estequiometría y conversiones exactas para simulación (`Humbird et al., 2011`, Tablas 9 y 14, pp. 28 y 31)

**A. Sacarificación enzimática (`R-03`):**

| Reacción química | Reactivo | Conversión fraccional |
| :--- | :--- | :---: |
| $(\text{Glucano})_n + n\,\text{H}_2\text{O} \to n\,\text{Glucosa}$ | Glucano | `90,0 %` |
| $(\text{Glucano})_n + \tfrac{1}{2}n\,\text{H}_2\text{O} \to \tfrac{1}{2}n\,\text{Celobiosa}$ | Glucano | `1,2 %` |
| $\text{Celobiosa} + \text{H}_2\text{O} \to 2\,\text{Glucosa}$ | Celobiosa | `100,0 %` |
| $(\text{Glucano})_n \to n\,\text{Oligomero glucosa}$ | Glucano | `4,0 %` |

**B. Fermentación de hexosas (`BF-02`) y pentosas (`BF-01`):**

| Reacción química | Reactivo | Conversión fraccional |
| :--- | :--- | :---: |
| $\text{Glucosa} \to 2\,\text{Etanol} + 2\,\text{CO}_2$ | Glucosa | `95,0 %` |
| $\text{Glucosa} + 0{,}047\,\text{CSL} + 0{,}018\,\text{DAP} \to 6\,\text{Biomasa} + 2{,}4\,\text{H}_2\text{O}$ | Glucosa | `2,0 %` |
| $\text{Glucosa} + 2\,\text{H}_2\text{O} \to 2\,\text{Glicerol} + \text{O}_2$ | Glucosa | `0,4 %` |
| $\text{Glucosa} + 2\,\text{CO}_2 \to 2\,\text{Acido succinico} + \text{O}_2$ | Glucosa | `0,6 %` |
| $3\,\text{Xilosa} \to 5\,\text{Etanol} + 5\,\text{CO}_2$ | Xilosa | `85,0 %` |
| $\text{Xilosa} + 0{,}039\,\text{CSL} + 0{,}015\,\text{DAP} \to 5\,\text{Biomasa} + 2\,\text{H}_2\text{O}$ | Xilosa | `1,9 %` |
| $3\,\text{Xilosa} + 5\,\text{H}_2\text{O} \to 5\,\text{Glicerol} + 2{,}5\,\text{O}_2$ | Xilosa | `0,3 %` |
| $\text{Xilosa} + \text{H}_2\text{O} \to \text{Xilitol} + 0{,}5\,\text{O}_2$ | Xilosa | `4,6 %` |
| $3\,\text{Xilosa} + 5\,\text{CO}_2 \to 5\,\text{Acido succinico} + 2{,}5\,\text{O}_2$ | Xilosa | `0,9 %` |

*(Nota: rendimiento estequiométrico teórico máximo de etanol sobre glucosa o xilosa = 0,511 g EtOH/g azúcar; en PSSF experimental sobre hueso de aceituna `Padilla-Rascón 2022` obtiene 47 g/L de etanol con 61,4 % del teórico, y `Romero-García 2022` obtiene ~162 kg EtOH/t b.s. integrando C5 + C6).*

---

## 6. Clarificación (`CF-01`), Destilación (`Z-01`, `Z-02`), Deshidratación (`A-03A/B`) y Lavado de Gases (`SC-01`)

### 6.1. Clarificación sólido-líquido
- En `Humbird (2011)` (pág. 44) los sólidos insolubles (lignina residual + celulosa no convertida) salen por fondos de la *beer column* y se deshidratan mediante filtro prensa hacia caldera (humedad de torta combinada ≈ 44 %).
- En nuestro diseño (`ACC-06`), el **decanter centrífugo `CF-01`** se sitúa **aguas arriba de `Z-01`** sobre el caldo C6 para retirar la torta *rich-lignin* antes de entrar a platos y hervidor (`E-05`), evitando ensuciamiento mecánico.

### 6.2. Especificaciones exactas de las columnas para ChemCAD (`Jafari-Gohargan 2026`, Sec. 2.1.4, 2.1.6, 2.1.8 y Tabla 4, pp. 4–5)

| Columna (Escenarios B) | Tipo / Eficiencia | N.º etapas | Plato alim. | $T$ ref. (°C) | $P$ (bar) | Condensador | Especificación de salida |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **1. Scrubber de gases (`SC-01`)** | Relleno, η = 80 % | `7` | `1` | `37` | `1,00` | — | Recupera `97 %` $\text{CO}_2$ en cabeza; retorna EtOH a destilación |
| **2. Beer column** | Platos perf., η = 80 % | `22` | `2` | `60` | `0,97` | Parcial | Concentra EtOH de `10 %` a `57 %` p/p; vapor alimenta rectificadora |
| **3. Rectificadora (`Z-01`)** | Platos perf., η = 80 % | `30` | `15` | `80,1–80,4` | `0,90` | Parcial | Cabeza `93 %` p/p EtOH (azeótropo); fondos `98 %` agua limpia |
| **4. Recuperadora Organosolv (`Z-02`)** | Platos perf., η = 80 % | `26` | `16` | `60` | `0,94` | Total | Concentra EtOH de `50 %` a `93 %` p/p; recupera `80 %` del disolvente |
| **5. Absorbedor biogás (`A-02`)** | Relleno aleat. | `11` | `11` | `20` | `10,0` | — | Biometano > 96 % CH₄ en cabeza; *flash* intermedio `10 -> 3 bar` |
| **6. Stripper de $\text{CO}_2$** | Relleno aleat. | `6` | `1` | `20` | `1,00` | — | $\text{CO}_2 > 90\,\%$ en cabeza; recicla agua limpia a `A-02` |

- **Tamices moleculares PSA (`A-03A/B`):** deshidratación en fase vapor con zeolita 3A desde 92,5–93 % p/p hasta **99,5–99,9 % p/p** (`Jafari-Gohargan 2026`, pág. 4; `Humbird 2011`, pág. 44). La corriente de regeneración sale al **70 % p/p EtOH** y se recircula a la rectificadora (`Humbird 2011`, pág. 44).

---

## 7. Digestión Anaerobia (`DA-01`) y Depuración EDARI (`CF-02`, `A-02`)

### 7.1. Parámetros de diseño y rendimientos verificados
| Parámetro | `Jafari-Gohargan (2026)` (Sec. 2.1.7–2.1.8, pág. 4) | `Humbird et al. (2011)` (Area 600, Tabla 22, pp. 48–49) |
| :--- | :--- | :--- |
| **Tipo de reactor** | **UASB** (*Upflow Anaerobic Sludge Blanket*) | Digestor anaerobio de alta carga + lagunas aerobias + MBR |
| **Temperatura y HRT** | **37 °C**, **HRT = 25 días** | Entrada a 50 °C (enfriada a mesófilo), pH 5,2 |
| **Carga orgánica de entrada** | Vinazas de `Z-01` + fondos de `Z-02` | DQO total = 64–87 g/L (DQO sol = 85 g/L) |
| **Eliminación de DQO anaerobia** | Hasta **90 %** | **91 %** de cada compuesto orgánico soluble (**86 % a biogás**, **5 % a masa celular**) |
| **Rendimiento de metano** | Biogás bruto → *upgrading* > 96 % CH₄ | **228 g CH₄ / kg DQO eliminada** |
| **Composición biogás bruto** | $\text{CH}_4 + \text{CO}_2$ | **51 % CH₄ / 49 % CO₂** (base molar seca) |
| **Producción de lodo celular** | Biofertilizante al **70 % humedad** tras *flash*/`CF-02` | **45 g masa celular / kg DQO digerida** |
| **Comportamiento de insolubles y sulfato** | Sólidos insolubles separados previamente | Celulosa, xilano y proteína insolubles se modelan **inertes**; SO₄²⁻ → H₂S (con DQO/SO₄²⁻ ≈ 20 dominan metanógenos) |
| **Afino aerobio posterior (EDARI)** | Reutilización máxima de agua limpia | Elimina **96 % de la DQO remanente** (74 % a $\text{CO}_2+\text{H}_2\text{O}$, 22 % a lodo); **reducción global de DQO = 99,6 %** |

### 7.2. Ecuación rápida de balance de digestión anaerobia para Python (basada en DQO)
Para cada compuesto orgánico soluble $i$ de fórmula $\text{C}_a\text{H}_b\text{O}_c$ (azúcares residuales, ácido acético, glicerol, furfural, etanol residual, extractivos) que entra en `DA-01`:
1. **DQO teórica unitaria (g O₂ / g i):**

$$
\text{DQO}_i = \frac{\left(a + \frac{b}{4} - \frac{c}{2}\right) \cdot 32.00}{M_i}
$$

2. **Fracción destruida (91 % en `Humbird 2011`):**
   - $\dot{m}_{\text{CH}_4} = 0{,}228 \cdot \dot{m}_{\text{DQO,elim}}$ (en kg/h, coherente con el valor estequiométrico de 0,25 kg CH₄/kg DQO afectado por la fracción a biogás 86/91 = 94,5 %).
   - $\dot{m}_{\text{lodo}} = 0{,}045 \cdot \dot{m}_{\text{DQO,elim}}$ (en kg b.s./h).
   - $\dot{n}_{\text{CO}_2} \approx (49/51)\,\dot{n}_{\text{CH}_4}$ (base seca; o por cierre exacto de balance atómico de carbono C).


---

## 8. Modelos Cinéticos y Ecuaciones de Diseño de Reactores (para Python y Anexo 7.2)

> **Nota de rigor metodológico:** Mientras que los balances globales estacionarios de `Jafari-Gohargan (2026)` y `Humbird (2011)` se resuelven mediante reactores estequiométricos por conversión fija (`RStoic`), el **dimensionamiento riguroso de los reactores y la simulación dinámica en Python** (`scipy.integrate.solve_ivp`) requieren ecuaciones cinéticas. A continuación se recogen los modelos cinéticos estándar de la literatura, distinguiendo explícitamente los parámetros medidos sobre biomasa de olivar (`Cuevas 2021`) de las constantes de referencia en lignocelulosa (`Saeman 1945`, `Kadam et al. 2004`) que deben calibrarse o justificarse al aplicarlas al olivar.

---

### 8.1. Reactor de Hidrólisis Ácida (`R-01`) — Modelo de Saeman (1945)

El fraccionamiento de hemicelulosas (xilano) en medio ácido diluido sigue un esquema irreversible de primer orden en serie (modelo clásico de Saeman, 1945; desarrollado en el libro local [Handbook of Cellulosic Ethanol, Amarasekara, 2013, Cap. 7, pp. 251–252](file:///F:/universidad/Mi_TFG/Bioetanol/Handbook%20of%20Cellulosic%20Ethanol%20--%20Ananda%20S_%20Amarasekara,%20Department%20of%20Chemistry,%20Prairie%20View%20--%201,%202013%20--%20Scrivener%20Publishing;%20John%20Wiley%20&%20Sons;%20--%209781118233009%20--%2098536b6312ff793a7.pdf)):

$$
\text{Xilano } (C_X) \xrightarrow{\;k_1\;} \text{Xilosa } (C_M) \xrightarrow{\;k_2\;} \text{Furfural y degradacion } (C_F)
$$

**Ecuaciones diferenciales de balance (reactor discontinuo o flujo pistón ideal PFR):**

$$
\frac{dC_X}{dt} = -k_1 C_X
$$

$$
\frac{dC_M}{dt} = \frac{150.13}{132.12}\, k_1 C_X - k_2 C_M
$$

$$
\frac{dC_F}{dt} = \frac{96.08}{150.13}\, k_2 C_M
$$

**Solución analítica para concentración de xilosa $C_M(t)$ (con $C_M(0) = 0$):**

$$
C_M(t) = 1.136\, C_{X0} \frac{k_1}{k_2 - k_1} \left( e^{-k_1 t} - e^{-k_2 t} \right)
$$

**Dependencia con temperatura y acidez (Arrhenius modificado):**

$$
k_i = A_i \, C_{\text{acido}}^{m_i} \, \exp\left(-\frac{E_{a,i}}{R T}\right)
$$

- **Rangos de energía de activación verificados en literatura para hemicelulosa de olivar / lignocelulosa:**
  - Hidrólisis de xilano a xilosa: $E_{a,1} \approx 80\text{--}120\;\text{kJ/mol}$ (típico 83–113 kJ/mol).
  - Degradación de xilosa a furfural: $E_{a,2} \approx 100\text{--}130\;\text{kJ/mol}$ (~123 kJ/mol reportado en hueso de aceituna a alta temperatura).
  - Celulosa cristalina (referencia original `Saeman, 1945`): $E_a \approx 179{,}5\;\text{kJ/mol}$ (42.900 cal/mol), mucho mayor que el xilano, lo que explica por qué a 128 °C se hidroliza >85–90 % del xilano preservando casi intacta la celulosa.
- **Factor de severidad combinado (CSF / $\log R_0$):**

$$
R_0 = \int_0^t \exp\left(\frac{T(\tau) - 100}{14.75}\right) d\tau, \qquad \text{CSF} = \log_{10}(R_0) - \text{pH}
$$

- **Volumen de reactor continuo (`R-01`):** $V_{\text{R-01}} = \frac{Q_v \cdot \tau}{\phi_{\text{ll}}}$ (con $\tau = 60\;\text{min}$ y factor de llenado $\phi_{\text{ll}} = 0{,}80$).

---

### 8.2. Reactor Organosolv (`R-02`) — Cinética Bifásica de Deslignificación

La deslignificación con etanol/agua suele modelarse mediante una **cinética bifásica de primer orden** (fracción de lignina de fácil disolución *bulk* $f_b$ y fracción residual recalcitrante $1 - f_b$):

$$
\frac{L(t)}{L_0} = f_b \exp(-k_b t) + (1 - f_b) \exp(-k_r t)
$$

- Con las condiciones de diseño de `R-02` (180 °C, 60 min, 1 % H₂SO₄ en `Jafari-Gohargan 2026`, ó 190 °C, 30 min en `Padilla-Rascón 2022`), el grado de deslignificación objetivo es $1 - L(t)/L_0 \approx 0{,}48\text{--}0{,}50$.
- **Volumen de reactor presurizado (`R-02`):** $V_{\text{R-02}} = \frac{Q_{v,\text{slurry}} \cdot \tau}{\phi_{\text{ll}}}$ (ASME VIII Div. 1, $P_{\text{op}} = 18{,}0\;\text{bar}$, $\tau = 60\;\text{min}$).

---

### 8.3. Hidrólisis Enzimática (`R-03`) — Dos Niveles de Modelización

#### Nivel A — Modelo empírico-difusional de Chrastil (calibrado experimentalmente en hueso de aceituna, [Cuevas et al., 2021](../Articulos/Cuevas%20(2021)%20-%20Ethanol%20production%20from%20olive%20stones%20through%20liquid%20hot%20water%20pre-treatment.pdf), Ec. 4, Tablas 3 y 5)
Adecuado para estimaciones rápidas y verificación directa contra datos experimentales de hueso de aceituna pretratado:

$$
g(t) = g_f \left[ 1 - \exp\left(-k_E C_{E0} t\right) \right]^n
$$

donde $g(t)$ es la concentración de D-glucosa en el instante $t$, $g_f$ es la concentración de glucosa en equilibrio (asíntota), $C_{E0}$ es la concentración inicial de enzima (g/dm³), $k_E$ es la constante cinética aparente y $n$ es el exponente de resistencia difusional ($n \to 1$ cuando el control es químico y la estructura está abierta; $n < 0{,}5$ cuando limita la difusión interna).

**Tabla 8.3A — Constantes experimentales de Chrastil medidas en hueso de aceituna ([Cuevas et al., 2021](../Articulos/Cuevas%20(2021)%20-%20Ethanol%20production%20from%20olive%20stones%20through%20liquid%20hot%20water%20pre-treatment.pdf), Tablas 3 y 5, pp. 6–7):**

| Ensayo (Pretratamiento LHW) | $\log R_0$ | $C_{E0}$ (g/dm³) | $k_E \times 10^3$ (dm³/(g·min)) | Exponente $n$ | $r^2$ | Régimen dominante |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `EH175-0` (175 °C, 0 min) | `2,73` | `1,08` | `0,33` | `0,22` | `0,978` | Control difusional fuerte |
| `EH190-0` (190 °C, 0 min) | `3,23` | `1,08` | `0,20` | `0,29` | `0,995` | Control difusional fuerte |
| `EH200-0` (200 °C, 0 min) | `3,46` | `1,08` | `0,08` | `0,25` | `0,993` | Control difusional fuerte |
| `EH200-1` (200 °C, 1 min) | `3,60` | `1,07` | `0,22` | `0,43` | `0,991` | Transición difusional |
| `EH200-2` (200 °C, 2 min) | `3,67` | `1,07` | `0,41` | `0,66` | `0,997` | Mixto difusión–reacción |
| `EH210-0` (210 °C, 0 min) | `3,79` | `1,09` | `0,20` | `0,60` | `0,995` | Mixto difusión–reacción |
| `EH225-0` (225 °C, 0 min) | `4,39` | `1,08` | `0,29` | `1,00` | `0,994` | Control químico (matriz abierta) |

#### Nivel B — Modelo mecanístico multirreacción con inhibición por producto ([Kadam, Rydholm & McMillan, 2004](https://doi.org/10.1021/bp034316x), *Biotechnol. Prog.* 20(3), 698–705)
Es el estándar de ingeniería para modelizar en Python la hidrólisis enzimática y acoplarla con fermentación (PSSF). Considera **adsorción de enzima tipo Langmuir** sobre la celulosa sólida ($S$) y **3 reacciones acopladas** con inhibición competitiva por celobiosa ($G_2$), glucosa ($G$) y xilosa ($X$):

1. **Esquema de 3 reacciones enzimáticas:**
   - **Reacción 1 ($r_1$, heterogénea):** Celulosa ($S$) → Celobiosa ($G_2$) por endoglucanasas y exoglucanasas (CBH).
   - **Reacción 2 ($r_2$, homogénea):** Celobiosa ($G_2$) → Glucosa ($G$) por β-glucosidasa.
   - **Reacción 3 ($r_3$, heterogénea):** Celulosa ($S$) → Glucosa ($G$) de forma directa.

2. **Isoterma de adsorción de Langmuir (enzima adsorbida $E_{i,B}$ vs. libre $E_{i,F}$):**

$$
E_{i,B} = \frac{E_{i,\text{max}} \, K_{i,\text{ad}} \, E_{i,F} \, S}{1 + K_{i,\text{ad}} \, E_{i,F}}
$$

3. **Expresiones de velocidad con inhibición competitiva por azúcares:**

$$
r_1 = \frac{k_{1r} \, E_{1,B} \, R_S \, S}{1 + \frac{G_2}{K_{1,\text{IC}}} + \frac{G}{K_{1,\text{IG}}} + \frac{X}{K_{1,\text{IX}}}}
$$

$$
r_2 = \frac{k_{2r} \, E_{2,F} \, G_2}{K_{2M} \left(1 + \frac{G}{K_{2,\text{IG}}} + \frac{X}{K_{2,\text{IX}}}\right) + G_2}
$$

$$
r_3 = \frac{k_{3r} \, E_{1,B} \, R_S \, S}{1 + \frac{G_2}{K_{3,\text{IC}}} + \frac{G}{K_{3,\text{IG}}} + \frac{X}{K_{3,\text{IX}}}}
$$

donde $R_S = \alpha (S / S_0)$ recoge la pérdida de reactividad del sustrato a medida que se consume la celulosa amorfa.

4. **Tabla 8.3B — Constantes cinéticas del modelo de [Kadam et al. (2004)](https://doi.org/10.1021/bp034316x) (referencia rastrojo de maíz pretratado; *orientativas a calibrar para olivar*):**

| Símbolo | Significado físico | Valor de referencia | Unidades | Estado / Fuente |
| :--- | :--- | :---: | :---: | :--- |
| $k_{1r}$ | Constante de velocidad celulosa → celobiosa ($r_1$) | `22,3` | g/(mg·h) | Verificado ([Kadam et al., 2004](https://doi.org/10.1021/bp034316x)) |
| $k_{2r}$ | Constante de velocidad celobiosa → glucosa ($r_2$, β-glucosidasa) | `7,18` | g/(mg·h) | Verificado ([Kadam et al., 2004](https://doi.org/10.1021/bp034316x)) |
| $k_{3r}$ | Constante de velocidad celulosa → glucosa directa ($r_3$) | `285,5` | g/(mg·h) | Verificado ([Kadam et al., 2004](https://doi.org/10.1021/bp034316x)) |
| $K_{1,\text{IC}}, K_{1,\text{IG}}, K_{1,\text{IX}}$ | Constantes de inhibición competitiva sobre $r_1$ (celobiosa, glucosa, xilosa) | *Pendiente* | g/kg | Revisar Tabla 1/2 en [Kadam et al. (2004)](https://doi.org/10.1021/bp034316x) |
| $K_{2M}, K_{2,\text{IG}}, K_{2,\text{IX}}$ | Constante de Michaelis e inhibición sobre $r_2$ (β-glucosidasa) | *Pendiente* | g/kg | Revisar Tabla 1/2 en [Kadam et al. (2004)](https://doi.org/10.1021/bp034316x) |
| $K_{3,\text{IC}}, K_{3,\text{IG}}, K_{3,\text{IX}}$ | Constantes de inhibición competitiva sobre $r_3$ | *Pendiente* | g/kg | Revisar Tabla 1/2 en [Kadam et al. (2004)](https://doi.org/10.1021/bp034316x) |
| $E_{i,\text{max}}, K_{i,\text{ad}}$ | Capacidad máxima y afinidad de adsorción Langmuir sobre celulosa | *Pendiente* | mg/g, g/mg | Revisar Tabla 1 en [Kadam et al. (2004)](https://doi.org/10.1021/bp034316x) |

5. **Balances diferenciales de materia en `R-03` (presacarificación sin levadura, $t \in [0, 4]$ h a 50 °C):**

$$
\frac{dS}{dt} = -r_1 - r_3
$$

$$
\frac{dG_2}{dt} = 1.056 \, r_1 - r_2
$$

$$
\frac{dG}{dt} = 1.111 \, r_3 + 1.053 \, r_2
$$

*(Factores estequiométricos de hidratación: $342{,}30 / (2 \times 162{,}14) = 1{,}056$ para celulosa → celobiosa; $180{,}16 / 162{,}14 = 1{,}111$ para celulosa → glucosa; $2 \times 180{,}16 / 342{,}30 = 1{,}053$ para celobiosa → glucosa).*

---

### 8.4. Fermentación C5 (`BF-01`) y PSSF C6 (`BF-02`) — Modelo Monod Extendido, Diseño de Volumen y Agitación

#### 1. Cinética microbiana con inhibición por sustrato, etanol y biomasa
Fuentes verificadas: [Veloso et al. (2026), Ec. 11 y Tabla 2, pp. 4–6](../Articulos/Model-based%20optimization%20of%20stripping%20onset%20in%20Saccharomyces%20cerevisiae%20very-high-gravity%20ethanol%20fermentations.pdf) ([DOI](https://doi.org/10.1016/j.bej.2025.110057)) y tabla comparativa de modelos en [Bioethanol and Beyond (Brienzo, pp. 125–128)](file:///F:/universidad/Mi_TFG/Bioetanol/Bioethanol%20and%20Beyond%20--%20Brienzo,%20Michel%20--%206fc119ad88991e9b233c68ab46771d07%20--%20Anna%E2%80%99s%20Archive.pdf).

Para *S. cerevisiae* industrial (cepa Y-904 en Veloso et al., 2026, extrapolable a Ethanol Red en `BF-02`), la velocidad específica de crecimiento $\mu$ sigue el modelo de Monod extendido con inhibición de sustrato ($K_{IS}$), etanol tipo Luong ($C_{E,\text{max}}$, $n$) y biomasa ($C_{X,\text{max}}$, $m$):

$$
\mu = \frac{\mu_{\text{max}} \cdot G}{K_S + G + \frac{G^2}{K_{IS}}} \cdot \left(1 - \frac{C_E}{C_{E,\text{max}}}\right)^{n} \cdot \left(1 - \frac{C_X}{C_{X,\text{max}}}\right)^{m}
$$

**Tabla 8.4 — Parámetros cinéticos y estequiométricos calibrados para *S. cerevisiae* ([Veloso et al., 2026](../Articulos/Model-based%20optimization%20of%20stripping%20onset%20in%20Saccharomyces%20cerevisiae%20very-high-gravity%20ethanol%20fermentations.pdf), Tabla 2, pág. 6; válidos en $28 \le T \le 34$ °C):**

| Parámetro | Correlación térmica ($T$ en °C) | Valor a 30 °C | Valor a 34 °C\* | Unidades | Significado físico |
| :--- | :--- | :---: | :---: | :---: | :--- |
| $\mu_{\text{max}}$ | $(0{,}206 \pm 0{,}019) + (0{,}0257 \pm 0{,}002)\,(T - 28)$ | `0,257` | `0,360` | h⁻¹ | Velocidad específica máx. de crecimiento |
| $K_S$ | $(22{,}275 \pm 4{,}106) + (0{,}235 \pm 0{,}017)\,(T - 28)$ | `22,75` | `23,69` | g/L | Constante de semisaturación (régimen alto azúcar; < 5 g/L en bajos azúcares) |
| $K_{IS}$ | $(182{,}322 \pm 9{,}151) - (0{,}437 \pm 0{,}021)\,(T - 28)$ | `181,4` | `179,7` | g/L | Constante de inhibición por sustrato |
| $C_{E,\text{max}}$ | $(124{,}366 \pm 2{,}043) - (3{,}552 \pm 0{,}172)\,(T - 28)$ | `117,3` | `103,1` | g/L | Etanol crítico que detiene el crecimiento |
| $n$ | $0{,}709 \pm 0{,}036$ (cte.) | `0,709` | `0,709` | — | Exponente de inhibición por etanol |
| $m$ | $3{,}584 \pm 0{,}363$ (cte.) | `3,584` | `3,584` | — | Exponente de inhibición por biomasa |
| $C_{X,\text{max}}$ | `320` (fijo) | `320` | `320` | g/L | Concentración máxima de biomasa celular |
| $Y_{X/S}$ | `0,0393` (fijo) | `0,0393` | `0,0393` | g/g | Rendimiento biomasa / sustrato (~4 %) |
| $Y_{P/S}$ | `0,466` (fijo) | `0,466` | `0,466` | g/g | Rendimiento etanol / sustrato (91 % del teórico 0,511 g/g) |

*\*Nota: Nuestra PSSF opera a 35 °C; los autores advierten explícitamente (pág. 7) no extrapolar linealmente por encima de 34 °C sin cautela porque el estrés térmico + etanol se acentúa. Usar los valores a 34 °C como referencia superior conservadora.*

> **¿Qué valores concretos adoptar y cómo influyen realmente en el volumen del biorreactor?**
> 1. **Para el cálculo del volumen de los fermentadores (`BF-01`, `BF-02`)**, el parámetro dominante es el **tiempo de residencia de lote ($t_{\text{reaccion}}$)** fijado por la experiencia industrial en lignocelulosa (4 h presacarificación en `R-03`, 48–72 h PSSF en `BF-02`, 96 h en `BF-01` + 8–12 h de CIP/carga/descarga), **no** una variación fina en $\mu_{\text{max}}$ o $K_S$.
> 2. **Para simular la curva de agotamiento de azúcar y verificar que el lote termina dentro de esas 48–72 h sin frenarse por etanol**, adopta un **vector único y consistente** —la columna de **34 °C de Veloso et al. (2026)**: $\mu_{\text{max}} = 0{,}360\;\text{h}^{-1}$, $K_{IS} = 179{,}7\;\text{g/L}$, $C_{E,\text{max}} = 103{,}1\;\text{g/L}$, $n = 0{,}709$, $m = 3{,}584$, $Y_{X/S} = 0{,}0393\;\text{g/g}$, $Y_{P/S} = 0{,}466\;\text{g/g}$ (y comprueba sensibilidad con $K_S = 2{,}0\;\text{g/L}$ frente a $23{,}69\;\text{g/L}$, ya que en PSSF la glucosa libre es baja). Dado que en nuestro proceso el etanol final ronda los 40–55 g/L (muy por debajo de $C_{E,\text{max}} = 103{,}1\;\text{g/L}$), la levadura no se paraliza por toxicidad de etanol.

#### 2. Sistema de EDOs acopladas para simular PSSF (`BF-02`, $t > 4$ h a 35 °C) en Python
Tras enfriar en `E-03` (50 → 35 °C) e inocular levadura ($C_{X0} = 0{,}25\text{--}1{,}0$ g/L), las enzimas continúan hidrolizando celulosa mientras la levadura consume glucosa simultáneamente (manteniendo $G$ baja y reduciendo la inhibición $G / K_{\text{IG}}$ en $r_1, r_2, r_3$):

$$
\frac{dS}{dt} = -r_1 - r_3
$$

$$
\frac{dG_2}{dt} = 1.056 \, r_1 - r_2
$$

$$
\frac{dG}{dt} = 1.111 \, r_3 + 1.053 \, r_2 - \frac{\mu}{Y_{X/S}} C_X
$$

$$
\frac{dC_X}{dt} = \mu \, C_X - k_d \, C_X
$$

$$
\frac{dC_E}{dt} = \frac{Y_{P/S}}{Y_{X/S}} \, \mu \, C_X
$$

*(Nota: en régimen de muy alta densidad celular $> 10\,\%$ en volumen, [Veloso et al., 2026](../Articulos/Model-based%20optimization%20of%20stripping%20onset%20in%20Saccharomyces%20cerevisiae%20very-high-gravity%20ethanol%20fermentations.pdf) corrigen adicionalmente los balances por la fracción abiótica $1 - C_X/\rho_X$ con $\rho_X = 390$ g/L y reparto intracelular de etanol $\gamma = 0{,}78$, Ec. 4–5 pág. 4).*

#### 3. Dimensionamiento de la batería de fermentadores (`BF-01` y `BF-02`)
Para operar en régimen semicontinuo (*batch* escalonado) con un tren continuo aguas arriba y aguas abajo:

$$
t_{\text{lote}} = t_{\text{llenado}} + t_{\text{reaccion}} + t_{\text{vaciado}} + t_{\text{CIP}}
$$

$$
V_{\text{total,util}} = Q_v \cdot t_{\text{lote}}, \qquad N_{\text{reactores}} = \left\lceil \frac{V_{\text{total,util}}}{\phi_{\text{ll}} \cdot V_{\text{unitario,max}}} \right\rceil
$$

donde $\phi_{\text{ll}} = 0{,}80$ (espacio libre del 20 % para espuma y desprendimiento de CO₂) y $t_{\text{CIP}} \approx 8\text{--}12$ h (referencia `Humbird 2011`, Tabla 10: 12 h de *turnaround*).

#### 4. Diseño de Agitación y Mezcla sin Daño Celular ni Enzimático (`R-03`, `BF-01`, `BF-02`)
En biorreactores anaerobios de gran volumen (no requieren transferencia de oxígeno $k_L a$), la agitación tiene como único objetivo **mantener los sólidos en suspensión, homogeneizar temperatura/pH y evitar gradientes locales**, protegiendo tanto a las enzimas celulasas (sensibles a desnaturalización en interfase gas-líquido por cizalla excesiva) como a las células (*S. cerevisiae* y *E. coli*, que tienen pared celular rígida y toleran mayor cizalla que células animales, pero sufren espuma y pérdida de viabilidad si se sobreagita):

| Criterio de diseño | Presacarificación `R-03` (slurry 15–20 % WIS) | Fermentación `BF-01` / `BF-02` (caldo licuado) | Justificación de ingeniería |
| :--- | :---: | :---: | :--- |
| **Tipo de rodete** | **Axial de bajo cizallamiento** (*Hydrofoil* A310 / turbina de palas inclinadas PBT 45°, doble o triple etapa) | **Axial de bajo cizallamiento** (*Hydrofoil* / PBT 45° montado en cabeza) | Maximiza caudal de bombeo axial ($N_Q$) con mínima cizalla local; evitar turbinas Rushton radiales ($N_p \approx 5$). |
| **Relación geométrica** | $D_i / D_T = 0{,}35\text{--}0{,}45$; $H / D_T \approx 1{,}5\text{--}2{,}0$; 4 deflectores ($B = D_T / 10$) | $D_i / D_T = 0{,}33\text{--}0{,}40$; $H / D_T \approx 1{,}6\text{--}2{,}0$; 4 deflectores | Evita vórtice central y zonas muertas en fondo. |
| **Velocidad de punta ($v_{\text{tip}}$)** | $\le 3{,}5\text{--}4{,}5$ m/s | $\le 3{,}0\text{--}4{,}0$ m/s | $v_{\text{tip}} = \pi N D_i$; mantiene la cizalla por debajo del umbral de daño enzimático/espumación (límite celular levadura ~5–7 m/s). |
| **Potencia específica ($P / V$)** | `0,20 – 0,50` kW/m³ (pico inicial antes de licuefacción) | `0,05 – 0,15` kW/m³ | Muy inferior a fermentadores aerobios (1–3 kW/m³); `R-03` requiere variador de frecuencia (VFD) al caer la viscosidad tras las primeras 2–4 h. |
| **Número de potencia ($N_p$)** | `0,3 – 0,4` (*Hydrofoil*) / `1,3` (PBT 45°, 4 palas) | `0,3 – 0,4` (*Hydrofoil*) / `1,3` (PBT 45°) | Permite calcular la potencia en el eje y el par de diseño. |

**Ecuaciones de cálculo del agitador (con corrección reológica para *slurry* no newtoniano):**

$$
v_{\text{tip}} = \pi \, N \, D_i, \qquad \dot{\gamma}_{\text{media}} = k_s \, N \quad (\text{Metzner-Otto, } k_s \approx 10\text{--}13)
$$

$$
\text{Re}_i = \frac{\rho \, N \, D_i^2}{\mu_{\text{app}}(\dot{\gamma}_{\text{media}})}, \qquad P_{\text{eje}} = N_p(\text{Re}_i) \, \rho \, N^3 \, D_i^5, \qquad P_{\text{motor}} = \frac{P_{\text{eje}}}{\eta_{\text{reductor}} \cdot \eta_{\text{motor}}}
$$

*(Nota: si se instalan $n_r$ rodetes en el mismo eje separados $\ge 1{,}5\,D_i$, la potencia total se aproxima como $P_{\text{total}} \approx n_r \cdot P_{\text{eje}}$; las propiedades reológicas $\mu_{\text{app}}(\dot{\gamma})$ enlazan directamente con nuestro módulo `transport_selector.py` en `F:\universidad\TFG\Programacion\`).*

---

### 8.5. Digestor Anaerobio UASB (`DA-01`) — Nivel 1 (Diseño por DQO/OLR) vs. Nivel 2 (Modelo Completo ADM1 de 26 Estados)

#### Nivel 1 — Modelo de diseño industrial por DQO y carga orgánica OLR (Recomendado para balances y volumen de `DA-01`)
Para el dimensionamiento básico del digestor mesófilo (37 °C) y el cierre global de balances de planta, la digestión anaerobia se modela mediante **cinética de primer orden sobre la DQO biodegradable soluble ($S_{\text{DQO}}$)** en mezcla completa:

$$
\frac{S_{\text{DQO,out}}}{S_{\text{DQO,in}}} = \frac{1}{1 + k_{\text{AD}} \cdot \text{HRT}} \qquad \Longrightarrow \qquad \eta_{\text{DQO}} = 1 - \frac{S_{\text{DQO,out}}}{S_{\text{DQO,in}}} \approx 0.90\text{--}0.91
$$

**Dimensionamiento del volumen del digestor UASB (`DA-01`) por doble criterio (hidráulico y carga orgánica OLR):**

$$
V_{\text{UASB}} = \max\left( Q_v \cdot \text{HRT}, \; \frac{Q_v \cdot \text{DQO}_{\text{in}}}{\text{OLR}_{\text{diseno}}} \right)
$$

- **Criterio de seguridad:** en reactores UASB industriales de alta carga sobre vinazas, la carga orgánica volumétrica típica se acota a $\text{OLR}_{\text{diseno}} = 8\text{--}15$ kg DQO/(m³·d), mientras que `Jafari-Gohargan (2026)` adopta HRT = 25 días a 37 °C. Se recomienda diseñar `DA-01` en **módulos paralelos** (p. ej. 2 × 55 % según la filosofía del Apartado 5.4.1 del Tomo I) para absorber la diferencia de carga entre campaña de hoja (`B-2`, pico) y campaña de hueso (`B-1`).

#### Nivel 1.5 — Modelo Dinámico Reducido AM2 (Bernard et al., 2001 — Implementado en Python)
Como punto óptimo entre el dimensionamiento estequiométrico (Nivel 1) y ADM1 (26 estados), se ha implementado en `F:\universidad\TFG\Programacion\modelo_am2_digestor.py` el **modelo dinámico AM2** (*Anaerobic Digestion Model No. 2*, Bernard, O., Hadj-Sadok, Z., Dochain, D., Genovesi, A., & Steyer, J.-P., 2001, *Biotechnol. Bioeng.* 75(4):424–438, `DOI: 10.1002/bit.10036`, calibrado originalmente sobre vinazas de destilería a $35\text{--}37\,{}^{\circ}\text{C}$).

##### Sistema de 6 EDOs acopladas y equilibrios físico-químicos
Las variables de estado son $X_1$ (biomasa acidogénica, $\text{g/L}$), $X_2$ (biomasa metanogénica, $\text{g/L}$), $S_1$ (DQO soluble biodegradable, $\text{g DQO/L}$), $S_2$ (ácidos grasos volátiles totales VFA base acetato, $\text{mmol/L}$), $Z$ (alcalinidad total, $\text{mmol/L}$) y $C$ (carbono inorgánico total $[\text{CO}_2(\text{ac})] + [\text{HCO}_3^-]$, $\text{mmol/L}$):

$$
\begin{aligned}
\frac{dX_1}{dt} &= \left(\mu_1(S_1) - \alpha D - k_{d1}\right) X_1, \qquad
\frac{dX_2}{dt} = \left(\mu_2(S_2) - \alpha D - k_{d2}\right) X_2 \\[4pt]
\frac{dS_1}{dt} &= D(S_{1,\text{in}} - S_1) - k_1 \mu_1(S_1) X_1 \\[4pt]
\frac{dS_2}{dt} &= D(S_{2,\text{in}} - S_2) + k_2 \mu_1(S_1) X_1 - k_3 \mu_2(S_2) X_2 \\[4pt]
\frac{dZ}{dt} &= D(Z_{\text{in}} - Z), \qquad
\frac{dC}{dt} = D(C_{\text{in}} - C) - q_C + k_4 \mu_1(S_1) X_1 + k_5 \mu_2(S_2) X_2
\end{aligned}
$$

con cinética de **Monod** para acidogénesis e **inhibición de Haldane por VFA** para metanogénesis, acopladas al equilibrio ácido-base y transferencia gas-líquido de $\text{CO}_2$ y $\text{CH}_4$:

$$
\mu_1(S_1) = \mu_{1,\max}\,\frac{S_1}{K_{S1} + S_1}, \qquad
\mu_2(S_2) = \mu_{2,\max}\,\frac{S_2}{K_{S2} + S_2 + S_2^2 / K_{I2}}
$$

$$
[\text{HCO}_3^-] \approx Z - S_2, \quad
[\text{CO}_2(\text{ac})] = C - [\text{HCO}_3^-], \quad
\text{pH} = -\log_{10}\!\left(K_b\,\frac{[\text{CO}_2(\text{ac})]}{[\text{HCO}_3^-]}\right)
$$

$$
q_M = k_6 \mu_2(S_2) X_2, \qquad
q_C = k_L a\left([\text{CO}_2(\text{ac})] - K_H P_C\right), \qquad
\frac{P_C}{P_T} = \frac{q_C}{q_C + q_M}
$$

##### Trazabilidad completa de parámetros (Literatura vs. Cálculo Estequiométrico vs. Planta)

**A. Parámetros tomados directamente de la literatura:**

| Parámetro | Valor | Unidades | Origen exacto |
| :--- | :---: | :---: | :--- |
| $\mu_{1,\max}$ | `1,20` | $\text{d}^{-1}$ | **Literatura** — Bernard et al. (2001), Tabla II (tasa máx. acidogénesis en vinazas, 37 °C). |
| $K_{S1}$ | `7,10` | $\text{g DQO/L}$ | **Literatura** — Bernard et al. (2001), Tabla II (semisaturación Monod). |
| $\mu_{2,\max}$ | `0,74` | $\text{d}^{-1}$ | **Literatura** — Bernard et al. (2001), Tabla II (tasa máx. metanogénesis). |
| $K_{S2}$ | `9,28` | $\text{mmol VFA/L}$ | **Literatura** — Bernard et al. (2001), Tabla II (semisaturación VFA). |
| $K_{I2}$ | `256,0` | $\text{mmol VFA/L}$ | **Literatura** — Bernard et al. (2001), Tabla II (constante de inhibición Haldane por VFA). |
| $k_L a$ | `19,8` | $\text{d}^{-1}$ | **Literatura** — Bernard et al. (2001), Tabla II (coef. transferencia $\text{CO}_2$ gas-líquido). |
| $K_H$ | `16,0` | $\text{mmol/(L}\cdot\text{atm)}$ | **Literatura** — Bernard et al. (2001), Tabla II (constante de Henry $\text{CO}_2$ a 37 °C). |
| $K_b$ | `6,5 × 10⁻⁷` | $\text{mol/L}$ | **Literatura** — $K_{a1}$ del sistema $\text{H}_2\text{CO}_3/\text{HCO}_3^-$ a 37 °C ($\text{p}K_a \approx 6{,}19$, Bernard 2001). |
| $k_{d1}, k_{d2}$ | `0,02` | $\text{d}^{-1}$ | **Literatura** — Batstone et al. (2002, IWA **ADM1**) y Metcalf & Eddy (2014): decaimiento mesófilo estándar para evitar divergencia de biomasa a SRT altos. |
| $\alpha = \text{HRT}/\text{SRT}$ | `0,20` | `—` | **Literatura (diseño UASB)** — Bernard (2001) usa $\alpha = 0{,}50$ en lecho fijo; en reactores **UASB de lodo granular**, la retención es mayor ($\alpha \in [0{,}15,\; 0{,}25] \implies \text{SRT} = 5 \times \text{HRT} \approx 15\text{ d}$). |
| `frac_biodegradable` | `0,90` | `—` | **Literatura del TFG** — `Jafari-Gohargan (2026)` (hasta 90 % elim. DQO en UASB) y `Humbird et al. (2011)` (91 % elim. DQO soluble). |
| $P_T$ | `1,10` | $\text{atm}$ | **Dato de proceso TFG** — Presión en espacio de cabeza de `DA-01` (corriente `27` a `1,1 bar` en `diseno_equipos.py`). |

**B. Coeficientes estequiométricos $k_1\dots k_6$ y factores DQO (obtenidos por cálculo de cierre de balance):**

> **Nota crítica de defensa para el tribunal:** Los coeficientes $k_1\dots k_6$ empíricos de la Tabla II original de Bernard et al. (2001) ($k_1 = 42{,}14$, $k_2 = 116{,}5$, $k_3 = 268$, $k_6 = 453$) fueron ajustados a una planta piloto específica y **no cierran el balance de DQO** (producen solo $0{,}105\text{ Nm}^3\text{ CH}_4/\text{kg DQO}$ frente al rendimiento real de $0{,}31\text{–}0{,}35\text{ Nm}^3\text{ CH}_4/\text{kg DQO}$). Por ello, en `modelo_am2_digestor.py` se conserva intacta la estructura cinética y de equilibrios de Bernard (2001), pero se calculan $k_1\dots k_6$ imponiendo **cierre exacto de DQO** a partir de los rendimientos celulares estándar de ADM1 / `Humbird (2011)` ($Y_1 = 0{,}05\text{ g }X_1/\text{g DQO}$, $Y_2 = 0{,}04\text{ g }X_2/\text{g DQO}_{\text{VFA}}$) y las equivalencias exactas ($1\text{ g biomasa } \text{C}_5\text{H}_7\text{O}_2\text{N} = 1{,}42\text{ g DQO}$; $1\text{ mmol acetato} = 0{,}064\text{ g DQO}$; $1\text{ mmol CH}_4 = 0{,}064\text{ g DQO}$):

| Parámetro | Valor | Fórmula / Justificación exacta |
| :--- | :---: | :--- |
| $k_1$ | `20,0 g DQO/g X₁` | **Calculado:** $k_1 = 1/Y_1 = 1/0{,}05 = 20{,}0$ ($7{,}1\%$ de la DQO pasa a biomasa $X_1$, $92{,}9\%$ a VFA). |
| $k_2$ | `290,3 mmol VFA/g X₁` | **Calculado:** $k_2 = \dfrac{20{,}0 \times (1 - 0{,}05 \times 1{,}42)}{0{,}064} = 290{,}3\text{ mmol VFA}_{\text{eq}}/\text{g }X_1$. |
| $k_3$ | `390,6 mmol VFA/g X₂` | **Calculado:** $k_3 = \dfrac{1}{Y_2 \times 0{,}064} = \dfrac{1}{0{,}04 \times 0{,}064} = 390{,}6$ ($5{,}7\%$ a biomasa $X_2$, $94{,}3\%$ a $\text{CH}_4$). |
| $k_6$ | `368,4 mmol CH₄/g X₂` | **Calculado:** $k_6 = 0{,}943 \times k_3 = 368{,}4$. Cierre global: $\frac{k_2}{k_1}\frac{k_6}{k_3} = 13{,}69\text{ mmol CH}_4/\text{g DQO} \equiv \mathbf{220\text{ g CH}_4/\text{kg DQO}_{\text{elim}}}$ (coincide al 96,5 % con los **228 g CH₄/kg DQO** de `Humbird 2011`, Tabla 22). |
| $k_4, k_5$ | `48,0` y `295,0 mmol CO₂/g X` | **Calibrado (balance de C):** reproduce la composición de biogás bruto de `Humbird (2011)` (**51 % CH₄ / 49 % CO₂** molar seco; AM2 predice `50,7 % CH₄`). |
| `cod_azucares` | `1,067 g DQO/g` | **Calculado (oxidación completa):** $\text{C}_6\text{H}_{12}\text{O}_6 + 6\,\text{O}_2 \to 6\,\text{CO}_2 + 6\,\text{H}_2\text{O} \implies (6 \times 32)/180 = 1{,}067$. |
| `cod_etanol` | `2,087 g DQO/g` | **Calculado (oxidación completa):** $\text{C}_2\text{H}_5\text{OH} + 3\,\text{O}_2 \to 2\,\text{CO}_2 + 3\,\text{H}_2\text{O} \implies (3 \times 32)/46{,}07 \approx 2{,}087$. |
| `cod_inhibidores` | `1,150 g DQO/g` | **Estimado estequiométrico:** mezcla de ácido acético (`1,067`), furfural (`1,667`) y HMF (`1,524`). |
| `cod_otros` | `1,350 g DQO/g` | **Estimado literatura:** extractivos y lignina soluble lignocelulósica (`1,3–1,5 g DQO/g`). |

**C. Variables de entrada calculadas dinámicamente desde `diseno_equipos.py`:**
- **$Q_{\text{in}}$ y $D = Q_{\text{in}}/V_{\text{liq}}$:** suma de caudales volumétricos reales de las corrientes `36b` + `21b` sobre el volumen líquido útil instalado ($V_{\text{liq}} = 0{,}85 \times 14.729 = 12.520\text{ m}^3$).
- **$S_{1,\text{in}}$ (`g DQO/L`):** $(\text{DQO}_{\text{tot}} / Q_{\text{in}}) \times 0{,}90$ a partir de las masas reales de azúcares, etanol residual, inhibidores y otros orgánicos de `36b + 21b` en cada campaña.
- **$S_{2,\text{in}}$ (`mmol/L`):** calculado a partir de los ácidos orgánicos/inhibidores entrantes en `36b` divididos por $0{,}060\text{ g/mmol}$ (`4–7 mmol/L`).
- **$Z_{\text{in}} = 75\text{ mmol/L}$ y $C_{\text{in}} = 85\text{ mmol/L}$:** supuesto operativo estándar de vinazas neutralizadas con $\text{Ca(OH)}_2/\text{NaOH}$ a $\text{pH} \approx 6{,}8\text{–}7{,}0$ antes de entrar al UASB ($75\text{ mmol/L} \equiv 3{,}75\text{ g CaCO}_3/\text{L}$, dentro del rango típico $2{,}5\text{–}5{,}0\text{ g CaCO}_3/\text{L}$ de Metcalf & Eddy).

##### Resultados estacionarios por campaña y transición dinámica anual (289 días)

| Campaña | $\text{OLR}$ ($\text{kg DQO/m}^3\cdot\text{d}$) | $\text{HRT}$ / $\text{SRT}$ (d) | $\eta_{\text{DQO,tot}}$ (%) | VFA $S_2$ ($\text{mmol/L}$) | pH | $Q_{\text{CH}_4}$ ($\text{Nm}^3/\text{h}$) | % $\text{CH}_4$ (vol.) | $P_{\text{th,CH}_4}$ (MW) | Margen lavado |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`B-1` (Hueso)** | `5,35` | `3,02 / 15,1` | `86,12 %` | `1,22` (`73,5 mg/L`) | `6,98` | `751,0` (`537,6 kg/h`) | `50,7 %` | `7,47` | `7,8×` |
| **`B-2` (Hoja)** | `5,33` | `2,97 / 14,8` | `85,98 %` | `1,24` (`74,6 mg/L`) | `6,98` | `744,1` (`532,6 kg/h`) | `50,7 %` | `7,40` | `7,7×` |
| **`B-4` (Madera)** | `5,98` | `3,20 / 16,0` | `86,88 %` | `1,16` (`69,9 mg/L`) | `6,97` | `844,1` (`604,2 kg/h`) | `50,8 %` | `8,39` | `8,3×` |

- **Simulación dinámica continua anual (289 días, `B-1 → B-2 → B-4`):** el pH permanece prácticamente invariante en $[6{,}968,\; 6{,}983]$ y los VFA no superan $1{,}41\text{ mmol/L}$ ($84{,}6\text{ mg/L} \ll K_{I2} = 256\text{ mmol/L}$), demostrando estabilidad operativa total frente a los cambios de biomasa. Gráfica generada en `F:\universidad\TFG\Programacion\simulacion_am2_da01.png` y resultados en `resultados_am2_da01.json`.

#### Nivel 2 — Ampliación opcional al Modelo Completo IWA ADM1 (26 Variables de Estado, Batstone et al., 2002)
**¿Se puede ampliar `DA-01` al modelo ADM1 completo en Python?** **Sí.** El modelo estándar internacional **ADM1** (*Anaerobic Digestion Model No. 1*, Batstone et al., 2002, IWA Scientific and Technical Report No. 13) modela dinámicamente los **5 pasos bioquímicos en serie/paralelo** (desintegración, hidrólisis, acidogénesis, acetogénesis y metanogénesis) más equilibrios ácido-base (pH) y transferencia gas-líquido ($\text{CH}_4$, $\text{CO}_2$, $\text{H}_2$) mediante **26 variables de estado en fase líquida** (más 3 en fase gas), resolubles en Python con integradores *stiff* (`scipy.integrate.solve_ivp(..., method='BDF')` o `Radau`):

| Bloque ADM1 | N.º estados | Variables de estado (todas en kg DQO/m³, salvo $S_{\text{IC}}, S_{\text{IN}}, S_{\text{cat}}, S_{\text{an}}$ en kmol/m³) |
| :--- | :---: | :--- |
| **Componentes solubles ($S_i$)** | `12` | Monosacáridos ($S_{\text{su}}$), aminoácidos ($S_{\text{aa}}$), ácidos grasos de cadena larga ($S_{\text{fa}}$), valérico ($S_{\text{va}}$), butírico ($S_{\text{bu}}$), propiónico ($S_{\text{pro}}$), acético ($S_{\text{ac}}$), hidrógeno ($S_{\text{h2}}$), metano disuelto ($S_{\text{ch4}}$), carbono inorgánico ($S_{\text{IC}}$), nitrógeno inorgánico ($S_{\text{IN}}$), solubles inertes ($S_I$). |
| **Componentes particulados ($X_i$)** | `12` | Compuesto complejo ($X_c$), carbohidratos ($X_{\text{ch}}$), proteínas ($X_{\text{pr}}$), lípidos ($X_{\text{li}}$), degradadores de azúcares ($X_{\text{su}}$), aminoácidos ($X_{\text{aa}}$), LCFA ($X_{\text{fa}}$), valerato/butirato ($X_{c4}$), propionato ($X_{\text{pro}}$), metanógenos acetoclásticos ($X_{\text{ac}}$), metanógenos hidrogenotróficos ($X_{\text{h2}}$), particulados inertes ($X_I$). |
| **Balance iónico / pH** | `2` | Cationes fuertes ($S_{\text{cat}}^+$) y aniones fuertes ($S_{\text{an}}^-$) + ecuación algebraica de electroneutralidad para resolver $[\text{H}^+]$ (pH) e inhibición por $\text{NH}_3$ libre y VFA. |
| **Fase gas (espacio de cabeza)** | `3` | Presiones parciales $p_{\text{gas,h2}}$, $p_{\text{gas,ch4}}$, $p_{\text{gas,co2}}$ y caudal de biogás $q_{\text{gas}}$. |

> **Recomendación de ingeniería para el TFG:**
> - **Para dimensionar el volumen de `DA-01` y los balances del Apartado 5.3 / Anexo 7.1**, usa el **Nivel 1 (DQO / OLR)**, ya que es 100 % trazable a `Jafari-Gohargan (2026)` y `Humbird (2011)` y no obliga a suponer el fraccionamiento en 12 compuestos orgánicos no medidos en las vinazas de olivar.
> - **Si deseas añadir ADM1 (Nivel 2) como estudio dinámico complementario** (p. ej. en un subapartado del Anexo 7.2 o 7.3), es especialmente valioso para **simular la transición de campaña (`B-1 → B-2 → B-4`)** y demostrar numéricamente que el pH se mantiene estable ($6{,}8\text{--}7{,}4$) sin acidificación por acumulación de ácidos grasos volátiles (VFA) ni inhibición por amoniaco libre.


---

## 9. Referencias Bibliográficas con Acceso Directo (PDF Local y DOI)

### Artículos e Informes Disponibles en `TFG/Articulos/`
1. **Jafari-Gohargan, M., Mohammadi, M., Mehrabani-Zeinabad, A., & Karimi, K. (2026).** *Techno-economic analysis of sustainable biofuel production from whole olive waste.* Fuel, 407, 137530. — [Abrir PDF local](../Articulos/Jafari-Gohargan%20(2026)%20-%20Techno-economic%20analysis%20of%20sustainable%20biofuel%20production%20from%20whole%20olive%20waste.pdf) | [DOI](https://doi.org/10.1016/j.fuel.2025.137530)
2. **Humbird, D., Davis, R., Tao, L., Kinchin, C., Hsu, D., Aden, A., et al. (2011).** *Process Design and Economics for Biochemical Conversion of Lignocellulosic Biomass to Ethanol.* NREL/TP-5100-47764. — [Abrir PDF local](../Articulos/Process%20Design%20and%20Economics%20for%20Biochemical%20Conversion%20of%20Lignocellulosic%20Biomass%20to%20Ethanol%20%20Humbird,%20D.,%20Davis,%20R.,%20Tao,%20L.,%20Kinchin,%20C.,%20Hsu,%20D.,%20Aden,%20A.,%20et%20al.%20(2011).pdf)
3. **Wooley, R. J., & Putsche, V. L. (1996).** *Development of an ASPEN PLUS Physical Property Database for Biofuels Components.* NREL/TP-425-20685 (DE96007902). — [Abrir PDF local](../Articulos/Development%20of%20an%20ASPEN%20PLUS%20Physical%20Property%20Database%20for%20Biofuels%20Components%20%20Wooley,%20R.%20J.,%20&%20Putsche,%20V.%20L.%20(1996).pdf) | [OSTI.gov](https://www.osti.gov/)
4. **Padilla-Rascón, C., Carvalheiro, F., Duarte, L. C., Roseiro, L. B., Ruiz, E., & Castro, E. (2022).** *An integrated olive stone biorefinery based on a two-step fractionation strategy.* Industrial Crops & Products, 187, 115157. — [Abrir PDF local](../Articulos/Padilla-Rascon%20(2022)%20-%20An%20integrated%20olive%20stone%20biorefinery%20based%20on%20a%20two-step%20fractionation%20strategy.pdf) | [DOI](https://doi.org/10.1016/j.indcrop.2022.115157)
5. **Romero-García, J. M., Susmozas, A., Padilla-Rascón, C., Manzanares, P., Castro, E., Oliva, J. M., & Romero, I. (2022).** *Ethanol production from olive stones using different process strategies.* Renewable Energy, 194, 1174–1183. — [Abrir PDF local](../Articulos/Romero-Garcia%20(2022)%20-%20Ethanol%20production%20from%20olive%20stones%20using%20different%20process%20strategies.pdf) | [DOI](https://doi.org/10.1016/j.renene.2022.06.022)
6. **Cuevas, M., Sánchez, S., & Romero, I. (2021).** *Ethanol production from olive stones through liquid hot water pre-treatment.* Fermentation, 7(1), 25. — [Abrir PDF local](../Articulos/Cuevas%20(2021)%20-%20Ethanol%20production%20from%20olive%20stones%20through%20liquid%20hot%20water%20pre-treatment.pdf)

### Libros Locales (`F:/universidad/Mi_TFG/Bioetanol/`) y Artículos con Acceso Directo
7. **Veloso, I. I. K., Mazziero, V. T., Lemos, D. A., Cruz, A. J. G., Cerri, M. O., & Badino, A. C. (2026).** *Model-based optimization of stripping onset in Saccharomyces cerevisiae very-high-gravity ethanol fermentations.* Biochemical Engineering Journal, 227, 110057. — [Abrir PDF local](../Articulos/Model-based%20optimization%20of%20stripping%20onset%20in%20Saccharomyces%20cerevisiae%20very-high-gravity%20ethanol%20fermentations.pdf) | [DOI: 10.1016/j.bej.2025.110057](https://doi.org/10.1016/j.bej.2025.110057)
8. **Amarasekara, A. S. (2013).** *Handbook of Cellulosic Ethanol.* Scrivener Publishing / John Wiley & Sons (Cap. 7: *Acid Hydrolysis of Cellulose and Hemicellulose*, pp. 251–252, cubre Saeman e hidrólisis ácida diluida). — [Abrir libro local](file:///F:/universidad/Mi_TFG/Bioetanol/Handbook%20of%20Cellulosic%20Ethanol%20--%20Ananda%20S_%20Amarasekara,%20Department%20of%20Chemistry,%20Prairie%20View%20--%201,%202013%20--%20Scrivener%20Publishing;%20John%20Wiley%20&%20Sons;%20--%209781118233009%20--%2098536b6312ff793a7.pdf)
9. **Brienzo, M. (Ed.).** *Bioethanol and Beyond.* (pp. 125–128 PDF: tabla comparativa de modelos cinéticos de fermentación Aiba, Andrew, Haldane, Han-Levenspiel, Luong y Moser; pp. 263 y 272: modelos de Philippidis). — [Abrir libro local](file:///F:/universidad/Mi_TFG/Bioetanol/Bioethanol%20and%20Beyond%20--%20Brienzo,%20Michel%20--%206fc119ad88991e9b233c68ab46771d07%20--%20Anna%E2%80%99s%20Archive.pdf)
10. **Wyman, C. E. (Ed.) (2018 / 1996).** *Handbook on Bioethanol: Production and Utilization.* CRC Press (Cap. *Cellulose Bioconversion Technology*, pp. 272–302 PDF: modelización SSF de Philippidis). — [Abrir libro local](file:///F:/universidad/Mi_TFG/Bioetanol/Handbook%20on%20Bioethanol_%20Production%20and%20Utilization_%20--%20Charles%20Wyman(Editor)%20--%20Applied%20energy%20technology%20series,%20Boca%20Raton,%202018%20--%20CRC%20Press,%20--%209780203752456%20--%203b61d9422008f8d8a6a2c9.pdf)
11. **Kadam, K. L., Rydholm, E. C., & McMillan, J. D. (2004).** *Development and Validation of a Kinetic Model for Enzymatic Saccharification of Lignocellulosic Biomass.* Biotechnology Progress, 20(3), 698–705. — [DOI: 10.1021/bp034316x](https://doi.org/10.1021/bp034316x)
12. **Saeman, J. F. (1945).** *Kinetics of Wood Saccharification — Hydrolysis of Cellulose and Decomposition of Sugars in Dilute Acid at High Temperature.* Industrial & Engineering Chemistry, 37(1), 43–52. — [DOI: 10.1021/ie50421a009](https://doi.org/10.1021/ie50421a009) *(referencia histórica original, accesible secundariamente vía Amarasekara, 2013).*
13. **Batstone, D. J., Keller, J., Angelidaki, I., Kalyuzhnyi, S. V., Pavlostathis, S. G., Rozzi, A., Sanders, W. T. M., Siegrist, H., & Vavilin, V. A. (2002).** *Anaerobic Digestion Model No. 1 (ADM1).* IWA Scientific and Technical Report No. 13, IWA Publishing. — [DOI: 10.2166/wst.2002.0292](https://doi.org/10.2166/wst.2002.0292) *(artículo de referencia del modelo ADM1 de 26 estados).*
14. **Doran, P. M. (2013).** *Bioprocess Engineering Principles* (2.ª ed.). Academic Press / Elsevier. *(Criterios de agitación en biorreactores, velocidad de punta, número de potencia $N_p$, mezcla no newtoniana de Metzner-Otto y protección frente a cizalla).*
