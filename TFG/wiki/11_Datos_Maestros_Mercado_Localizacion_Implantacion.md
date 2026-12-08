---
tipo: sintesis
area: mercado
estado: cerrado
actualizado: 2026-11-29
fuentes:
  - "Estudio_de_Mercado/estudio_mercado2.tex"
  - "Localizacion/estudio_localizacion.tex"
  - "Implantacion/estudio_implantacion.tex"
---

# 11. Datos Maestros Consolidados: Mercado, Localización e Implantación

> **Propósito:** Reunir en una sola página de consulta rápida **todos los datos numéricos, tablas, composiciones, puntuaciones y especificaciones** que ya hemos trabajado y cerrado en las tres memorias iniciales del TFG, armonizados bajo la base operativa única de **`6.936 h/año` (`289 días`, `17,301 t b.s./h`)**.
>
> **Enlaces relacionados:** [00_INDICE_SEGUNDO_CEREBRO.md](00_INDICE_SEGUNDO_CEREBRO.md) · [01_Mercado_y_Capacidad.md](01_Mercado_y_Capacidad.md) · [02_Localizacion_y_Parcela_Loja.md](02_Localizacion_y_Parcela_Loja.md) · [12_Lista_Maestra_Corrientes_y_Componentes.md](12_Lista_Maestra_Corrientes_y_Componentes.md)

---

## Bloque A — Estudio de Mercado (`estudio_mercado2.tex`)

### A.1. Composición Química de las Biomasas (Criterio de Doble Base)

Para evitar incoherencias entre la caracterización de laboratorio y los modelos de simulación en Aspen Plus, el proyecto distingue explícitamente dos bases de composición (Tabla 3.1 `tab:composicion_comparada` de `estudio_mercado2.tex`):

#### 1. Base Estructural Normalizada para Simulación Aspen Plus (Jafari-Gohargan et al., 2026, Tabla 2)
*(Usada para el balance estequiométrico de polímeros en reactores `R-01`, `R-02`, `R-03`, `BF-01`, `BF-02`)*

| Biomasa (Escenario) | Glucano (% p/p) | Galactano (% p/p) | Xilano (% p/p) | Lignina (% p/p) | Suma (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Hueso de aceituna (`B-1`)** | 38,27 | 9,84 | 23,36 | 28,53 | 100,00 |
| **Hoja de olivo (`B-2`)** | 53,00 | 20,64 | 8,34 | 18,02 | 100,00 |
| **Madera de poda (`B-4`)** | 33,23 | 30,99 | 16,00 | 19,78 | 100,00 |
| *Orujo de aceituna (`B-3`, excluido)* | *38,08* | *14,42* | *19,04* | *28,46* | *100,00* |

#### 2. Base Seca Bruta de Campo (Morán-Alarcón et al., 2026 / Romero-García et al., 2022)
*(Usada para recepción, pesaje, humedad de secado en `S-01`, cenizas en caldera `Q-01` y purgas)*

| Biomasa | Celulosa (%) | Hemicelulosa (%) | Lignina Klason (%) | Extractivos (%) | Cenizas (%) | Humedad entrada (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Hueso (`B-1`)** | 20,9 | 26,0 | 35,6 | 6,3 | 0,6 | 8,0 |
| **Hoja (`B-2`)** | 11,8 | 4,5 | 19,3 | 38,8 | 3,7 | 35,0 – 40,0 |
| **Madera poda (`B-4`)** | 21,6 | 14,5 | 17,7 | 28,6 | 3,9 | 20,0 |

---

### A.2. Capacidad Nominal, Campañas Estacionales y Stocks Máximos (`B-5*`)

- **Alimentación anual total:** `120.000 t b.s./año` (se excluye el orujo `B-3` por competencia con orujeras y extracción de aceite de orujo).
- **Régimen operativo único armonizado:** **`6.936 h/año`** (`289 días/año`, `24 h/día`), dejando **`1.824 h/año`** (`76 días`) para paradas técnicas de mantenimiento programado y vacaciones obligatorias en agosto.
- **Caudal seco nominal constante a proceso:** `120.000 / 6.936 = 17,301 t b.s./h` (`17.301 kg b.s./h`).

| Campaña | Biomasa | Masa anual (t b.s./año) | Reparto (%) | Horas de campaña (h/año) | Días equiv. | Stock máx. mensual (t b.s.) | Humedad diseño (%) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Campaña 1 (`B-1`)** | Hueso de aceituna | 15.000 | 12,50 % | **867 h** | 36,1 d | 11.500 | 8,0 % |
| **Campaña 2 (`B-2`)** | Hoja de olivo | 40.000 | 33,33 % | **2.312 h** | 96,3 d | 9.554 | 40,0 % |
| **Campaña 3 (`B-4`)** | Madera de poda | 65.000 | 54,17 % | **3.757 h** | 156,5 d | 41.581 | 20,0 % |
| **TOTAL (`B-5*`)** | **Mezcla estacional** | **120.000** | **100,00 %** | **6.936 h** | **289,0 d** | **53.081** *(pico conjunto)* | — |

---

### A.3. Caudales Envolventes de Diseño ($Q_{\text{máx}}$ a `6.936 h/año`)

Estos valores fijan el dimensionamiento hidráulico, térmico y mecánico de los equipos en el escenario más desfavorable entre las tres campañas (Tabla 7.3 de `estudio_mercado2.tex`):

| Concepto / Corriente | Caudal Envolvente $Q_{\text{máx}}$ | Campaña gobernante / Observación | Producción / Consumo anual (`B-5*`) |
| :--- | :---: | :--- | :---: |
| **Biomasa seca a reactores** | **17.301 kg/h** | Constante en las 3 campañas | 120.000 t b.s./año |
| **Biomasa húmeda en recepción** | **28.835 kg/h** | Hoja (`B-2`, 40 % humedad) | ~161.250 t b.h./año |
| **Agua evaporada en secado (`S-01`)** | **10.030 kg/h** | Hoja (`B-2`, secado 40 % $\to$ 8 %) | — |
| **Ácido sulfúrico ($\text{H}_2\text{SO}_4$)** | **160,2 kg/h** | Hidrólisis ácida diluida `R-01` | ~1.111 t/año |
| **Amoniaco anhidro ($\text{NH}_3$)** | **57,1 kg/h** | Neutralización `TN-01` (pH 6,8) | ~396 t/año |
| **Complejo enzimático (*Cellic CTec2*)** | **91,3 g/h** | Sacarificación `R-03` (dosis base) | — |
| **Bioetanol 2G anhidro ($>99,5\%$)** | **2.523 kg/h** (`3.196 L/h`) | Madera (`B-4`) | **15.672 t/año** |
| **Lignina técnica pura ($90\%$)** | **2.414 kg/h** | Hueso (`B-1`) | **9.847 t/año** |
| **Fracción sólida rica en lignina** | **15.278 kg/h** | Torta residual a caldera `Q-01` | **87.747 t/año** |
| **$\text{CO}_2$ biogénico ($>98\%$)** | **8.849 kg/h** | Fermentación + upgrading `A-02` | **51.213 t/año** |
| **Biofertilizante sólido (`CF-02`)** | **751 kg/h** | Lodos digeridos deshidratados | **5.173 t/año** |
| **Biogás depurado (`DA-01`/`A-02`)** | **5.241,9 m³/h** | Digestión anaerobia vinazas/efluentes | **35.150.068 m³/año** |
| **Vapor de alta presión (HP)** | **119,43 t/h** | Demanda térmica pico integrada | — |

---

### A.4. Modelos de Mercado, Precios, Ingresos y Servicios Auxiliares

- **Consumo Nacional Aparente (CNA) Bioetanol España 2025:** `225.136 t/año`.
  - Cuota de la planta en España: **`6,96 %`** del CNA.
  - Cuota de la planta en la UE-27 (`4,99 Mt/año`): **`0,314 %`** (planta precio-aceptante sin riesgo de saturación).
- **Modelo de Demanda Jackson-Black:** $j = 0,9498$, $Q_0 = 249,65\text{ kt}$, $R^2 = 0,9977$.
- **Modelo de Precios Massey-Black:** $m_B = 1,0078$, $R^2 = 0,9919$ $\implies$ proyección UE 2026 = **`991,66 €/t`**.
- **Precio de diseño Bioetanol 2G (Anexo IX RED III, doble cómputo):** **`1.200 $/t`** (`1.101 €/t`, prima verde del `+11,0 %` sobre bioetanol 1G).
- **Ingresos anuales estimados (`B-5*`):** **`30.664.756,50 $/año`** (**`28,13 M€/año`**).
- **Coste anual de reactivos principales:** **`975.634 $/año`** (**`0,90 M€/año`**).
- **Tarifas de referencia de servicios auxiliares (utilities):**
  - Vapor HP: **`13,07 $/t`**
  - Vapor LP: **`7,00 $/t`**
  - Agua de proceso/refrigeración: **`0,06 $/t`**
  - Electricidad: **`0,078 $/kWh`**

---

## Bloque B — Estudio de Localización (`estudio_localizacion.tex`)

### B.1. Macrolocalización (Método de Factores Ponderados)

| Provincia candidata | Puntuación Global | Resultado | Ventajas / Datos clave (SABI & MIEA) |
| :--- | :---: | :---: | :--- |
| **Granada (Poniente Granadino)** | **8,97** | **1.ª — GANADORA** | Ratio SABI **`128,47 M€/competidor`** (máxima rentabilidad / menor saturación); potencia térmica industrial biomasa solo **`137,1 MW`** (baja competencia por materia prima). |
| **Córdoba (Subbética)** | 8,42 | 2.ª | Ratio SABI `84,40 M€/comp.`; alta competencia biomásica (`414,1 MW` térmicos instalados). |
| **Jaén (Sierra Sur)** | 7,48 | 3.ª | Ratio SABI `63,18 M€/comp.`; máxima saturación biomásica (`497,1 MW` térmicos instalados). |

### B.2. Microlocalización (Método de Brown-Gibson, $\alpha = 0,70$)

$$M_i = \alpha \cdot FO_i + (1 - \alpha) \cdot FS_i \qquad \text{con } FO_i = \frac{1/C_i}{\sum (1/C_j)}$$

| Emplazamiento candidato | Coste anual $C_i$ (€/año) | Factor Objetivo ($FO_i$) | Factor Subjetivo ($FS_i$) | Medida $M_i$ ($\alpha = 0,70$) | Ranking |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **P.I. San Isidro — Loja (Granada)** | **1.450.000 €** | **0,3503** | **0,3800** | **0,3592** | **1.º — GANADOR** |
| P.I. Los Santos — Lucena (Córdoba) | 1.520.000 € | 0,3341 | 0,3500 | 0,3389 | 2.º |
| P.I. Llano Mazuelos — Alcalá la Real (Jaén) | 1.610.000 € | 0,3155 | 0,2700 | 0,3019 | 3.º |

> **Análisis de sensibilidad:** Loja lidera tanto en $FO_i$ como en $FS_i$, por lo que resulta **estrictamente dominante para cualquier $\alpha \in [0, 1]$**.

### B.3. Ficha Técnica de la Parcela e Infraestructuras (Loja)

- **Dirección y Referencia Catastral:** Calle Almendro n.º 1, P.I. San Isidro, Loja (Granada) — **`0032503VG0103C0000QR`**.
- **Superficie neta real:** **`24.637,2 m²`** (conexión directa con Autovía A-92).
- **Suministro eléctrico:** Línea subterránea de Media Tensión a **`20 kV`** desde SET Loja (`66/20 kV`), Centro de Transformación propio de **`3.500 kVA`** (cargas críticas: molienda `450 kW`, bombeo `350 kW`) + **turbogenerador de contrapresión de `3,0 MW`** en cogeneración.
- **Combustible auxiliar de arranque:** Depósito de GLP de **`15 m³`** para arranque de caldera `Q-01`.
- **Abastecimiento de agua:** Acometida municipal $\varnothing\,200\text{ mm}$ a **`4,2 bar`** con capacidad hasta **`12,0 L/s`** (procedente de MASb `051.040` Sierra Gorda–Zafarraya, Confederación Hidrográfica del Guadalquivir).
- **Saneamiento:** **EDARI propia** (digestión anaerobia `DA-01` + tratamiento físico-químico/biológico) para vertido conforme a ordenanza municipal y reutilización de agua clarificada.

### B.4. Plantilla Operativa Directa (17 Trabajadores)

| Categoría | Puestos detallados | N.º Personas |
| :--- | :--- | :---: |
| **Técnicos y Gestión** | 1 Director de Planta · 1 Resp. Calidad / HSE · 4 Jefes de Turno (régimen 4 turnos rotativos) | **6** |
| **Operación y Mantenimiento** | 6 Operadores de Proceso Químico · 2 Operadores Parque Biomasas · 2 Técnicos Mantenimiento/Instrumentación · 1 Almacén y Expedición | **11** |
| **TOTAL PLANTILLA FIJA** | *(+ >35 empleos indirectos en logística agrícola, poda y transporte)* | **17** |

---

## Bloque C — Estudio de Implantación (`estudio_implantacion.tex`)

### C.1. Parámetros Urbanísticos (PGOU Loja) y Seguridad

- **Superficie de parcela:** `24.637,2 m²` = `24.500,0 m²` (13 actividades SLP) + `137,2 m²` (reserva técnica / ajuste perimetral).
- **Ocupación edificada:** `13.800 m²` (**`56,0 %`** < `70,0 %` máximo PGOU).
- **Retranqueos mínimos:** `8,0 m` a viales públicos / `5,0 m` a linderos laterales y fondo.
- **Aparcamiento:** **`85 plazas`** (turismos, visitantes y zona pesada).
- **Vientos dominantes:** **`O–SO`** (las unidades con emisión/riesgo térmico `Q-01` y ATEX `Z-01`/`D-01`/tanques etanol se ubican a sotavento de oficinas y laboratorio).
- **Accesibilidad y vialidad:** **5 accesos** perimetrales diferenciados (logística biomasa, expedición etanol/productos, personal/oficinas, emergencia), **6 pasos de cebra** y **Punto de Reunión de Emergencia (`P.R.E.`)** junto a acceso seguro.

### C.2. Desglose de las 13 Actividades SLP y Criterios de Adyacencia Muther

| ID | Actividad / Zona | Superficie (m²) | Clave de Adyacencia Muther (`A` = Obligatoria / `X` = Prohibida) |
| :---: | :--- | :---: | :--- |
| **1** | Recepción, Báscula y Parque de Biomasas | 6.000 | `A` con Acondicionamiento (2) y Vial pesado; `X` con Oficinas (11) y ATEX (6). |
| **2** | Acondicionamiento, Secado y Molienda (`S-01`, `M-01`) | 2.000 | `A` con Parque (1) y Pretratamiento/Proceso (3). |
| **3** | Área de Proceso Químico (Hidrólisis, Organosolv, SSF) | 3.200 | `A` con Acondicionamiento (2), Destilación (4) y Laboratorio (10). |
| **4** | Destilación, Deshidratación y Recuperación Etanol (`Z-01`, `D-01`, `A-03`) | 1.400 | `A` con Proceso (3) y Parque de Tanques Etanol (6); zona **ATEX**. |
| **5** | Digestión Anaerobia, Biogás y EDARI (`DA-01`, `A-02`, `CF-02`) | 2.200 | `A` con Proceso (3) y Caldera (7); `X` con Oficinas (11). |
| **6** | Parque de Tanques (Etanol 2G, Reactivos APQ, Lignina) | 2.000 | `A` con Destilación (4) y Expedición; cubetos **APQ-01 / APQ-06**; `X` con Caldera (7). |
| **7** | Caldera de Biomasa/Biometano, Cogeneración (`Q-01`) y Servicios | 1.800 | `A` con Proceso (3), Biogás (5) y CT eléctrico; `X` con Tanques ATEX (6). |
| **8** | Taller de Mantenimiento y Almacén de Repuestos | 700 | `A` con Proceso (3) y Servicios (7). |
| **9** | Sala de Control Central (DCS / SCADA) | 400 | Visual y acceso rápido a Proceso (3) y Destilación (4); edificio protegido. |
| **10** | Laboratorio de Control de Calidad e I+D | 400 | Accesible directamente desde zona técnica y Oficinas (11). |
| **11** | Oficinas Administrativas, Vestuarios y Comedor | 800 | A barlovento (`O–SO`), segregado de tráfico pesado; `X` con (1), (5), (6). |
| **12** | Aparcamiento, Portería y `P.R.E.` | 1.600 | `85 plazas`, control de acceso independiente. |
| **13** | Viales Interiores, Muelles y Zonas Verdes / Perimetrales | 2.000 | Anillo perimetral contra incendios (`> 5 m` ancho) + 6 pasos de cebra. |
| — | **TOTAL SLP (+ `137,2 m²` reserva parcela)** | **24.500,0** | **Total Catastral = `24.637,2 m²`** |
