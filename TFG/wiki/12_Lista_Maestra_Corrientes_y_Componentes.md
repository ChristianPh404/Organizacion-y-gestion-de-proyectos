---
tipo: entidad
area: proceso
estado: activo
actualizado: 2026-11-29
fuentes:
  - "Planos_DWG/Fatima.dwg (MPRE y D_bloques)"
  - "Estudio_de_Mercado/estudio_mercado2.tex"
  - "Memoria_ingenieria_y_mercado.md"
  - "TFG/wiki/10_Ingesta_Seminario2_y_Reactores.md"
---

# 12. Lista Maestra de Corrientes (`01..46`) y Componentes del Proceso

> **Propósito:** Referencia directa de **qué componentes químicos y físicos lleva exactamente cada corriente** del diagrama de bloques (`D_bloques`) y del diagrama preliminar de flujo (`MPRE`), sus condiciones operativas, equipos origen/destino y propiedades fisicoquímicas clave para simulación (Aspen Plus / ChemCAD) y diseño hidráulico.
>
> **Enlaces relacionados:** [03_Ingenieria_Proceso_y_Balances.md](03_Ingenieria_Proceso_y_Balances.md) · [04_Planos_AutoCAD_y_Modificaciones.md](04_Planos_AutoCAD_y_Modificaciones.md) · [11_Datos_Maestros_Mercado_Localizacion_Implantacion.md](11_Datos_Maestros_Mercado_Localizacion_Implantacion.md) · [13_Formulario_Ecuaciones_de_Diseno.md](13_Formulario_Ecuaciones_de_Diseno.md)

---

## 1. Tabla Maestra de Corrientes por Sección (`01` a `46`)

### Sección 1 — Acondicionamiento Mecánico y Térmico de Biomasa

| Nº | Corriente | Origen $\to$ Destino | Fase | $T$ (°C) / $P$ (bar) | Componentes que lleva | Caudal Ref. ($Q_{\text{máx}}$ a `6.936 h/año`) |
| :---: | :--- | :--- | :---: | :---: | :--- | :--- |
| **01** | Biomasa húmeda de entrada | Parque (`1`) $\to$ Secadero `S-01` | S | 20 °C / 1 bar | Celulosa (glucano), hemicelulosa (xilano, galactano), lignina, extractivos, cenizas, $\text{H}_2\text{O}$ (8–40 %) | `28.835 kg/h` (hoja) / `17.301 kg b.s./h` |
| **02** | Biomasa seca | `S-01` $\to$ Molino `M-01` | S | 65 °C / 1 bar | Biomasa seca ($\le 8\%$ humedad; agua evaporada en `S-01` hasta `10.030 kg/h`) | `18.805 kg/h` (base 8 % hum.) |
| **03** | Biomasa molida | `M-01` $\to$ Tamiz `T-01` | S | 45 °C / 1 bar | Biomasa triturada con distribución granulométrica mixta | `18.805 kg/h` + reciclo `06` |
| **04** | Biomasa tamizada | `T-01` $\to$ Reactor `R-01` | S | 40 °C / 1 bar | Biomasa acondicionada ($\varnothing \le 3,35\text{ mm}$): glucano, galactano, xilano, lignina, cenizas | `17.301 kg b.s./h` |
| **06** | Rechazo de tamiz | `T-01` $\to$ `M-01` (reciclo) | S | 40 °C / 1 bar | Fracción gruesa ($\varnothing > 3,35\text{ mm}$) de biomasa seca | ~5–10 % de `03` |

---

### Sección 2 — Hidrólisis Ácida Diluida, Lavado y Detoxificación C5

| Nº | Corriente | Origen $\to$ Destino | Fase | $T$ (°C) / $P$ (bar) | Componentes que lleva | Caudal Ref. / Notas |
| :---: | :--- | :--- | :---: | :---: | :--- | :--- |
| **05** | Ácido sulfúrico diluido | Tanque APQ $\to$ `R-01` | L | 25 °C / 3 bar | $\text{H}_2\text{SO}_4$ (0,5–2 % p/p en disolución acuosa), $\text{H}_2\text{O}$ | `160,2 kg/h` $\text{H}_2\text{SO}_4$ puro |
| **07** | Slurry hidrolizado ácido | `R-01` $\to$ `E-04` $\to$ Filtro `F-01` | S+L | 128 °C $\to$ 50 °C / 3 $\to$ 1 bar | **Sólido (WIS):** celulosa + lignina + cenizas; **Líquido:** xilosa, arabinosa, galactosa, glucosa parcial, furfural, HMF, ácido acético, $\text{H}_2\text{SO}_4$, $\text{H}_2\text{O}$ | Enfriado en `E-04` antes de `F-01` (`ACC-04`) |
| **46** | Agua desmineralizada de lavado | Servicios $\to$ Filtro `F-01` | L | 50 °C / 2 bar | $\text{H}_2\text{O}$ desmineralizada (ratio lavado `2:1` agua/torta) | Añadida en `ACC-01` (tabla `MPRE` col. 46) |
| **08** | Sólidos WIS lavados | `F-01` $\to$ Reactor Organosolv `R-02` | S (torta) | 50 °C / 1 bar | Celulosa (glucano), lignina insoluble, trazas de xilano no hidrolizado, $\text{H}_2\text{O}$ retenida (~50 % hum.) | Alimentación sólida libre de ácido libre |
| **09** | Prehidrolizado ácido líquido | `F-01` $\to$ Columna carbón `A-01` | L | 50 °C / 1,5 bar | $\text{H}_2\text{O}$, xilosa (C5 mayoritaria), glucosa, galactosa, furfural, HMF, ácido acético, fenoles solubles, $\text{H}_2\text{SO}_4$ | pH ~1,5–2,0 |
| **45** | Carbón activo fresco/regenerado | Silo $\to$ `A-01` | S | 25 °C / 1 bar | Carbón activo granular (CAG) | Adsorbente de furfural/HMF/fenoles |
| **44** | Carbón activo agotado | `A-01` $\to$ Caldera `Q-01` / Reg. | S | 50 °C / 1 bar | Carbón activo + furfural, HMF y fenoles adsorbidos | Valorización energética en `Q-01` |
| **22** | Amoniaco anhidro | Tanque APQ $\to$ `TN-01` | G/L | 20 °C / 8 bar | $\text{NH}_3$ anhidro ($>99,5\%$) | `57,1 kg/h` máx. |
| **20** | Sulfato amónico cristalizado | Cristalizador `CR-01` $\to$ Ensacado | S | 35 °C / 1 bar | $(\text{NH}_4)_2\text{SO}_4$ sólido (subproducto fertilizante) | Generado al neutralizar $\text{H}_2\text{SO}_4 + 2\text{NH}_3$ |
| **10** | Hidrolizado C5 detoxificado | `CR-01` $\to$ Fermentador `BF-01` | L | 35 °C / 1 bar | $\text{H}_2\text{O}$, xilosa, glucosa, galactosa, sales residuales (pH `6,8`, libre de inhibidores) | Sustrato fermentación C5 |
| **32** | Inóculo fermentación C5 | Propagador $\to$ `BF-01` | L+S | 35 °C / 1 bar | *Escherichia coli* SL100 (cepa etanologénica C5) + nutrientes (extracto levadura/sales) | ~5–10 % v/v |
| **33** | Vino fermentado C5 | `BF-01` $\to$ Columna `Z-01` | L | 35 °C / 2 bar | $\text{H}_2\text{O}$, etanol ($\text{C}_2\text{H}_5\text{OH}$), biomasa celular *E. coli*, azúcares residuales, ácido acético, sales | A destilación (con `CO2` venteado a `A-02`/lavador) |

---

### Sección 3 — Pretratamiento Organosolv y Recuperación de Lignina Pura

| Nº | Corriente | Origen $\to$ Destino | Fase | $T$ (°C) / $P$ (bar) | Componentes que lleva | Caudal Ref. / Notas |
| :---: | :--- | :--- | :---: | :---: | :--- | :--- |
| **43** | Disolvente Organosolv | Mezclador `M-01` $\to$ `R-02` | L | 60 °C / 15 bar | Etanol (`50–60 % p/p`) + $\text{H}_2\text{O}$ (`40–50 % p/p`) | Formado por reciclo `41` + agua `42` |
| **11** | Slurry Organosolv | `R-02` $\to$ Flash `V-101` | S+L | 180–195 °C / 15–20 bar | **Sólido:** pulpa celulósica deslignificada; **Líquido:** etanol, $\text{H}_2\text{O}$, lignina disuelta, furfural, acético | Despresurización súbita en `V-101` |
| **Vol.** | Vapores flash Organosolv | `V-101` (cabeza) $\to$ Condensador / `D-01` | V | 85–95 °C / 1,2 bar | Etanol vapor, $\text{H}_2\text{O}$ vapor, trazas de furfural y volátiles | Recuperación energética y de disolvente |
| **12** | Licor negro + pulpa celulósica | `V-101` (fondo) $\to$ Filtro `F-02` | S+L | 85 °C / 1,2 bar | Pulpa celulósica sólida + licor etanol/agua con lignina disuelta | Separación sólido-líquido |
| **13** | Licor negro con lignina | `F-02` $\to$ Precipitador `G-01` | L | 80 °C / 1,2 bar | Etanol, $\text{H}_2\text{O}$, lignina Organosolv disuelta, extractivos solubles | Licor rico en lignina |
| **16** | Agua de precipitación | Servicios $\to$ `G-01` | L | 25 °C / 2 bar | $\text{H}_2\text{O}$ fría (dilución 3:1 para bajar % etanol y precipitar lignina) | Dilución controlada |
| **18** | Suspensión de lignina | `G-01` $\to$ Centrífuga `C-01` | S+L | 40 °C / 1,5 bar | Lignina Organosolv precipitada (sólido fino) + fase acuosa-etanólica diluida | Separación centrífuga |
| **19** | Lignina técnica pura | `C-01` $\to$ Secado / Ensacado | S | 40 °C / 1 bar | **Lignina Organosolv alta pureza (`>90 %`)**, humedad residual | **`Q_máx = 2.414 kg/h`** (`9.847 t/año`) |
| **21** | Efluente acuoso-etanólico | `C-01` $\to$ `D-01` / `DA-01` | L | 40 °C / 1,5 bar | $\text{H}_2\text{O}$, etanol diluido (tras recuperación en `D-01`, fondos acuosos a `DA-01`), DQO soluble | Carga orgánica a biogás |

---

### Sección 4 — Presacarificación Enzimática y Fermentación C6 (SSF)

| Nº | Corriente | Origen $\to$ Destino | Fase | $T$ (°C) / $P$ (bar) | Componentes que lleva | Caudal Ref. / Notas |
| :---: | :--- | :--- | :---: | :---: | :--- | :--- |
| **14** | Pulpa celulósica lavada | `F-02` $\to$ Reactor `R-03` | S (torta) | 50 °C / 1 bar | Celulosa accesible (glucano >75 % b.s.), lignina residual, $\text{H}_2\text{O}$ | Sustrato enzimático |
| **15** | Cóctel enzimático | Dosificación $\to$ `R-03` | L | 10 °C / 1 bar | *Cellic CTec2* (celulasas + $\beta$-glucosidasas en tampón acuoso) | `91,3 g/h` (base diseño) |
| **39** | Caldo presacarificado | `R-03` $\to$ `E-03` $\to$ `BF-02` | S+L | 50 °C $\to$ 35 °C / 1,5 bar | $\text{H}_2\text{O}$, glucosa libre, celobiosa, celulosa residual, lignina residual, enzimas activas | Enfriado de 50 °C a 35 °C en `E-03` (`ACC-03`) |
| **37** | Tampón citrato sódico | Preparación $\to$ `R-03` / `BF-02` | L | 25 °C / 1,5 bar | Citrato sódico / ácido cítrico en $\text{H}_2\text{O}$ (control `pH 4,8`) | Regulación pH enzimático |
| **38** | Inóculo levadura C6 | Propagador $\to$ `BF-02` | L+S | 35 °C / 1 bar | *Saccharomyces cerevisiae* (Ethanol Red) + sales nutritivas | Fermentación C6 |
| **39b** | Caldo SSF fermentado | `BF-02` $\to$ Centrífuga `CF-01` | S+L | 35 °C / 1,5 bar | $\text{H}_2\text{O}$, etanol (6–10 % p/p), torta sólida de lignina residual + levadura, glicerol, ácidos orgánicos | Clarificación previa a `Z-01` (`ACC-05`) |
| **39s** | Torta de lignina residual | `CF-01` $\to$ `S-02` $\to$ Caldera `Q-01` | S | 35 °C / 1 bar | Lignina insoluble no extraída, celulosa residual, biomasa celular, $\text{H}_2\text{O}$ | **`Q_máx = 15.278 kg/h`** (`87.747 t/año`) |
| **39L** | Vino C6 clarificado | `CF-01` $\to$ Columna `Z-01` | L | 35 °C / 2 bar | $\text{H}_2\text{O}$, etanol, trazas de glucosa, glicerol y solubles (libre de sólidos en suspensión) | Evita ensuciamiento de platos en `Z-01` |

---

### Sección 5 — Destilación, Deshidratación y Recirculación de Disolvente

| Nº | Corriente | Origen $\to$ Destino | Fase | $T$ (°C) / $P$ (bar) | Componentes que lleva | Caudal Ref. / Notas |
| :---: | :--- | :--- | :---: | :---: | :--- | :--- |
| **34** | Etanol azeotrópico | `Z-01` / `TKR-01` $\to$ `D-01` / `A-03` | V/L | 78,2 °C / 1,1 bar | Etanol (`~93 % p/p`) + $\text{H}_2\text{O}$ (`~7 % p/p`) | Cerca del azeótropo (95,6 % p/p) |
| **35** | Extracción lateral furfural | `Z-01` $\to$ Recuperación / `Q-01` | L | ~95 °C / 1,2 bar | Furfural ($\text{C}_5\text{H}_4\text{O}_2$), $\text{H}_2\text{O}$, trazas de etanol y aceite de fusel | Purga para evitar acumulación |
| **36** | Vinazas de fondo | `Z-01` $\to$ `E-06` $\to$ `DA-01` | L | 105 °C $\to$ 37 °C / 1,5 bar | $\text{H}_2\text{O}$, azúcares no fermentados, glicerol, ácido acético, sales, alta DQO | Recuperación de calor en `E-06` |
| **41** | Etanol recirculado | `D-01` $\to$ Mezclador `M-01` | L | 60 °C / 2 bar | Etanol recuperado (`~92–95 % p/p`) + $\text{H}_2\text{O}$ | Circuito cerrado Organosolv |
| **42** | Agua de reposición Organosolv | Servicios $\to$ `M-01` | L | 25 °C / 2 bar | $\text{H}_2\text{O}$ desmineralizada | Ajuste relación etanol/agua |
| **40** | **Bioetanol 2G anhidro** | Tamices `A-03A/B` $\to$ Tanques APQ | L | 35 °C / 1,5 bar | **Etanol $\text{C}_2\text{H}_5\text{OH}$ (`>99,5 % p/p`, norma EN 15376)**, $\text{H}_2\text{O} < 0,3\%$ | **`Q_máx = 2.523 kg/h`** (`15.672 t/año`) |

---

### Sección 6 — Digestión Anaerobia, Upgrading de Biogás y Valorización

| Nº | Corriente | Origen $\to$ Destino | Fase | $T$ (°C) / $P$ (bar) | Componentes que lleva | Caudal Ref. / Notas |
| :---: | :--- | :--- | :---: | :---: | :--- | :--- |
| **25** | Lodos digeridos | `DA-01` $\to$ Centrífuga `CF-02` | S+L | 37 °C / 1,2 bar | Biomasa anaerobia digerida, materia orgánica estabilizada, N/P/K, $\text{H}_2\text{O}$ | Purga de digestor mesófilo |
| **26** | **Biofertilizante sólido** | `CF-02` $\to$ Almacén | S | 35 °C / 1 bar | Digerido sólido deshidratado (rico en N, P, K y materia orgánica) | **`Q_máx = 751 kg/h`** (`5.173 t/año`) |
| **44w** | Agua clarificada de digestor | `CF-02` $\to$ EDARI / Reciclo | L | 35 °C / 1,5 bar | $\text{H}_2\text{O}$ clarificada con baja DQO residual | Reutilizable en lavados/servicios |
| **27** | Biogás bruto | `DA-01` $\to$ Compresor $\to$ `A-02` | G | 37 °C / 1 $\to$ 10 bar | $\text{CH}_4$ (`55–65 %`), $\text{CO}_2$ (`35–45 %`), $\text{H}_2\text{S}$ (trazas), $\text{H}_2\text{O}$ saturada | **`Q_máx = 5.241,9 m³/h`** |
| **28** | Agua de lavado a presión | Servicios $\to$ Columna `A-02` | L | 20 °C / 10 bar | $\text{H}_2\text{O}$ fría a alta presión (absorción física de $\text{CO}_2$ y $\text{H}_2\text{S}$) | Water scrubbing |
| **29** | Aire de desorción (stripping) | Soplante $\to$ Desorbedor `A-02` | G | 25 °C / 1,2 bar | Aire atmosférico ($\text{N}_2$, $\text{O}_2$) | Regeneración del agua de lavado |
| **30** | **$\text{CO}_2$ biogénico** | `BF-01`/`BF-02` + `A-02` $\to$ Comp./Venta | G | 30 °C / 1,5 bar | $\text{CO}_2$ (`>98 %` seco), trazas de $\text{H}_2\text{O}$ | **`Q_máx = 8.849 kg/h`** (`51.213 t/año`) |
| **31** | **Biometano depurado** | `A-02` (cabeza) $\to$ Caldera `Q-01` | G | 25 °C / 8 bar | $\text{CH}_4$ (`>96 %`), $\text{CO}_2 < 3\%$, $\text{H}_2\text{S} < 5\text{ ppm}$ | Combustible limpio a caldera `Q-01` |

---

## 2. Propiedades Clave de Componentes para Simulación y Seguridad

| Componente | Fórmula | PM (g/mol) | $T_{\text{eb}}$ (1 atm) | $\rho$ (20 °C) | Riesgo / Normativa | Material recomendado |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Agua** | $\text{H}_2\text{O}$ | 18,02 | 100,0 °C | 998 kg/m³ | — | Acero al carbono / AISI 304 |
| **Etanol** | $\text{C}_2\text{H}_5\text{OH}$ | 46,07 | 78,37 °C | 789 kg/m³ | **ATEX Zona 1/2**, APQ-01 ($T_{\text{infl}} = 13\,{}^{\circ}\text{C}$) | AISI 304L / 316L |
| **Ácido sulfúrico** | $\text{H}_2\text{SO}_4$ | 98,08 | 337 °C | 1.830 kg/m³ (98%) | **APQ-06** (corrosivo grave) | **Hastelloy C-276** (`R-01` a 128 °C), PTFE/316L en frío |
| **Amoniaco anhidro** | $\text{NH}_3$ | 17,03 | -33,3 °C | 682 kg/m³ (líq.) | **APQ-04 / APQ-05** (tóxico, inflamable) | Acero al carbono / AISI 316 (nunca cobre/latón) |
| **Furfural** | $\text{C}_5\text{H}_4\text{O}_2$ | 96,08 | 161,7 °C | 1.160 kg/m³ | Tóxico, combustible ($T_{\text{infl}} = 60\,{}^{\circ}\text{C}$) | AISI 316L |
| **Ácido acético** | $\text{CH}_3\text{COOH}$ | 60,05 | 117,9 °C | 1.049 kg/m³ | Corrosivo, combustible | AISI 316L |
| **Glucosa / Xilosa** | $\text{C}_6\text{H}_{12}\text{O}_6$ / $\text{C}_5\text{H}_{10}\text{O}_5$ | 180,16 / 150,13 | Desc. | ~1.540 kg/m³ (sól.) | Solubles en agua (azúcares C6/C5) | AISI 304L / 316L (grado sanitario en `BF`) |
| **Metano (Biometano)** | $\text{CH}_4$ | 16,04 | -161,5 °C | 0,668 kg/m³ (gas) | **ATEX Zona 1/2** (LIE 5 % – LSE 15 %) | Acero al carbono / AISI 316L |
| **Dióxido de carbono** | $\text{CO}_2$ | 44,01 | -78,5 °C (subl.) | 1,84 kg/m³ (gas) | Asfixiante en espacios confinados | Acero al carbono / AISI 304L (húmedo: 316L) |
| **Lignina Organosolv** | Polímero aromático | — | — | ~1.300 kg/m³ | **ATEX Polvo (Zona 21/22)** en seco | AISI 304L / toma de tierra antiestática |
