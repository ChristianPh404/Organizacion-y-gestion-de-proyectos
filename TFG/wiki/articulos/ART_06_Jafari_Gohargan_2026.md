---
tipo: articulo_cientifico
id: ART_06
autores: ["Maryam Jafari-Gohargan", "Mohsen Mohammadi", "Arjomand Mehrabani-Zeinabad", "Keikhosro Karimi"]
anio: 2026
equipos_tfg: ["R-02", "V-101", "F-02", "G-01", "C-01", "TN-01", "CR-01", "R-03", "BF-02", "SC-01", "Z-01", "Z-02", "A-03", "DA-01", "A-02", "M-01"]
pdf_original: "F:\\universidad\\4º\\proyectos\\Organizacion y gestion de proyectos\\TFG\\Articulos\\Jafari-Gohargan (2026) - Techno-economic analysis of sustainable biofuel production from whole olive waste.pdf"
---

# Análisis tecnoeconómico de la producción sostenible de biocombustibles a partir de residuos integrales del olivar (Jafari-Gohargan et al., 2026)

## 1. Ficha Bibliográfica

- **Título original:** *Techno-economic analysis of sustainable biofuel production from whole olive waste*
- **Autores:** Maryam Jafari-Gohargan, Mohsen Mohammadi, Arjomand Mehrabani-Zeinabad, Keikhosro Karimi
- **Año:** 2026 *(disponible en línea desde el 19 de noviembre de 2025)*
- **Revista:** *Fuel*, Vol. 407 (2026), 137530
- **DOI:** `https://doi.org/10.1016/j.fuel.2025.137530`
- **Ruta del PDF local:** `F:\universidad\4º\proyectos\Organizacion y gestion de proyectos\TFG\Articulos\Jafari-Gohargan (2026) - Techno-economic analysis of sustainable biofuel production from whole olive waste.pdf`

---

## 2. Resumen Técnico en Español

El artículo desarrolla un análisis técnico y económico completo de una biorrefinería integrada capaz de transformar todos los residuos lignocelulósicos del olivar —hueso de aceituna, hoja de olivo, orujo y madera de poda, tanto de forma individual como en mezcla— en bioetanol anhidro (`99,9 % p/p`), biometano (`> 96 % CH₄`), lignina pura (`90 %` pureza), `CO₂` de grado alimentario (`> 90–98 %`) y biofertilizante (incluido sulfato amónico). Para el fraccionamiento de la biomasa se evalúan dos rutas tecnológicas en paralelo: pretratamiento Organosolv con etanol/agua al `75 % v/v` (conjunto de escenarios A) y pretratamiento Organosolv catalizado con `1 %` de `H₂SO₄` (conjunto de escenarios B), seguidos de presacarificación y sacarificación-fermentación simultáneas (PSSF), destilación/deshidratación con tamices moleculares, recuperación del disolvente Organosolv y digestión anaerobia tipo UASB de las vinazas y corrientes residuales con posterior *upgrading* del biogás mediante lavado con agua a presión.

La metodología se basa en datos experimentales previos (Najafi et al., 2021) escalados mediante simulación rigurosa de balances de materia y energía en **Aspen Plus v11**, empleando los modelos termodinámicos **NRTL** (fase líquida) y **SRK** (fase vapor) junto con la base de componentes lignocelulósicos del NREL. El dimensionamiento de equipos, el CAPEX, el OPEX y los indicadores de rentabilidad (periodo de retorno PP, índice de rentabilidad PI, tasa de retorno neto NRR y precio equivalente en gasolina) se calcularon en **Aspen Process Economic Analyzer (APEA) v11** bajo una base operativa de `8.000 h/año`, horizonte de `20 años` y TIR objetivo del `20 %`. Asimismo, se realizó un análisis de sensibilidad frente a la capacidad de planta (`100–600 %`), el precio de la materia prima, la electricidad y los productos finales.

Los resultados demuestran que las plantas dedicadas exclusivamente a hueso de aceituna a pequeña escala (`15 kt/año`, escenarios A-1 y B-1) no son económicamente viables (`PI = 0,7–0,8`), mientras que la operación integrada con la mezcla de todos los residuos a `160 kt/año` (escenarios A-5 y B-5) alcanza la máxima viabilidad económica: `CAPEX = 75,74 M$` (A-5) y `77,0 M$` (B-5), `OPEX = 25,60–25,62 M$/año`, `PP = 4,23–4,28 años`, `PI = 1,75–1,78` y un precio equivalente de gasolina de `0,56–0,57 $/L`. La digestión anaerobia representa la partida de inversión más elevada (`17,5–19,76 M$` en mezcla), seguida del pretratamiento y la recuperación de etanol. Además, aunque el catalizador ácido mejora el rendimiento de separación de lignina (`32–48 %` en B frente a `24–35 %` en A), la necesidad de neutralización con amoniaco compensa el ahorro en equipos posteriores, haciendo los indicadores globales muy próximos entre A-5 y B-5.

---

## 3. Datos Cuantitativos Extraídos Relevantes para el TFG

### 3.1. Definición de escenarios y composición normalizada de materias primas (Tablas 1 y 2)

| Escenario (A: Organosolv / B: Organosolv + 1 % H₂SO₄) | Biomasa | Capacidad (t b.s./año) | Glucano (% p/p) | Galactano (% p/p) | Xilano (% p/p) | Lignina (% p/p) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **A-1 / B-1** | Hueso de aceituna | `15.000` | `38,27` | `9,84` | `23,36` | `28,53` |
| **A-2 / B-2** | Hoja de olivo | `40.000` | `53,00` | `20,64` | `8,34` | `18,02` |
| **A-3 / B-3** | Orujo | `40.000` | `38,08` | `14,42` | `19,04` | `28,46` |
| **A-4 / B-4** | Madera de poda | `65.000` | `33,23` | `30,99` | `16,00` | `19,78` |
| **A-5 / B-5** | Mezcla de residuos | `160.000` | `38,97` | `22,08` | `15,53` | `22,42` |

### 3.2. Condiciones de operación y especificaciones de columnas de separación (Sec. 2.1, 2.2 y Tablas 3–4)

| Unidad / Columna | Condiciones operativas y diseño verificado | Rendimiento / Especificación de salida |
| :--- | :--- | :--- |
| **Pretratamiento Organosolv (`R-02`)** | Etanol/agua `75 % v/v`, relación S/L `1:8`, `180 °C`, `60 min` (`+ 1 % H₂SO₄` en B); *flash* bifásico + filtro + 2 lavados en contracorriente de 4 etapas | Separación de lignina: `24–35 %` (A) y `32–48 %` (B; hasta `48 %` en B-1 y `40 %` en B-4); lignina al `90 %` pureza (`10 %` humedad) |
| **Neutralización ácida (solo Esc. B)** | Neutralización con `NH₃` de fondos de columna recuperadora | Genera `(NH₄)₂SO₄` como fertilizante (`650–6.871 t/año` en B) |
| **PSSF (`R-03` / `BF-02`)** | *Cellic CTec2* a `45 °C`, `24 h`; enfriamiento a `37 °C` + *S. cerevisiae* CCUG 53310, `72 h` | Etanol en caldo: `10 % p/p` a entrada de *beer column* |
| **1. Scrubber de gases (`SC-01`)** | `7` etapas relleno, η = `80 %`, alim. etapa `1`, `37 °C`, `1 bar` | Recupera `97 %` del `CO₂` por cabeza; retorna etanol a *beer column* |
| **2. Beer column** | `22` platos perf., η = `80 %`, alim. plato `2`, `60 °C`, `0,97 bar`, cond. parcial | Concentra etanol de `10 %` a `57 % p/p`; vapor calienta la rectificadora |
| **3. Rectificadora (`Z-01`)** | `30` platos perf., η = `80 %`, alim. plato `15`, `80,13–80,44 °C`, `0,90 bar`, cond. parcial | Cabeza `93 % p/p` etanol; fondos `98 % p/p` agua limpia |
| **Deshidratación (tamices moleculares)** | Zeolita / tamiz molecular en vapor de cabeza de rectificadora | Bioetanol grado combustible `99,9 % p/p` |
| **4. Recuperadora Organosolv (`Z-02`)** | `22` platos (A, alim. `2`) / `26` platos (B, alim. `16`), η = `80 %`, `60 °C`, `0,94 bar`, cond. total | Concentra etanol de `50 %` a `93 % p/p`; recupera `80 %` del disolvente |
| **Digestor anaerobio UASB (`DA-01`)** | Mesófilo `37 °C`, `TRH = 25 días`, seguido de tanque *flash* | Reduce hasta `90 %` de DQO; lodo biofertilizante al `70 %` humedad |
| **5. Absorbedor de biogás (`A-02`)** | `11` etapas relleno aleatorio, alim. plato `11`, `20 °C`, `10 bar`; *flash* intermedio `10 → 3 bar` | Biometano `> 96 %` pureza en cabeza (enfriado a `1 °C` a almacenamiento) |
| **6. Stripper de CO₂** | `6` etapas relleno aleatorio, alim. plato `1` (`2` en A-3/B-3), `20 °C`, `1 bar` (aire contracorriente) | `CO₂ > 90 %` en cabeza; recircula agua regenerada al absorbedor `A-02` |

### 3.3. Balances anuales de producción, CAPEX, OPEX y rentabilidad (Tablas 5–13)

| Parámetro (Año base 2022, 8.000 h/año) | A-1 (Hueso) | B-1 (Hueso) | A-2 (Hoja) | B-2 (Hoja) | A-4 (Madera) | B-4 (Madera) | A-5 (Mezcla) | B-5 (Mezcla) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Etanol producido (t/año)** | `2.244` | `2.028` | `4.178` | `4.166` | `10.162` | `9.478` | `22.490` | `23.444` |
| **Lignina pura 90 % (t/año)** | `1.521` | `2.093` | `2.172` | `2.489` | `4.290` | `5.265` | `11.832` | `14.197` |
| **Biogás / Biometano (Mm³/año)** | `3,934` | `3,912` | `12,195` | `12,119` | `19,123` | `19,119` | `23,434` | `22,461` |
| **CAPEX total (M$)** | `33,40` | `31,96` | `41,85` | `48,01` | `55,52` | `55,42` | `75,74` | `77,00` |
| **— Inversión Digestión Anaerobia (M$)** | `4,67` | `3,60` | `6,90` | `9,68` | `11,56` | `10,90` | `19,76` | `17,50` |
| **— Inversión Pretratamiento (M$)** | `2,30` | `2,30` | `3,15` | `3,15` | `4,24` | `4,21` | `9,70` | `9,77` |
| **— Inversión Recup. Etanol + Destilación (M$)** | `5,69` | `5,68` | `7,01` | `7,03` | `9,20` | `9,20` | `13,61` | `13,40` |
| **OPEX reportado en resumen (M$/año)** | `3,70` | `3,40` | — | — | — | — | `25,60` | `25,62` |
| **Periodo de retorno PP (años)** | `0` (inviable) | `0` (inviable) | `8,19` | `10,66` | `6,96` | `7,42` | `4,28` | `4,23` |
| **Índice de rentabilidad (PI)** | `0,70` | `0,80` | `1,32` | `1,17` | `1,43` | `1,38` | `1,75` | `1,78` |
| **NRR (%)** | `-29,31` | `-19,98` | `32,56` | `18,79` | `43,15` | `37,98` | `76,42` | `79,05` |
| **Capacidad mínima viable $C_{\min}$ (kt/año)** | `30` | `30` | `34` | `32` | `49` | `45,5` | `80` | `88` |
| **Precio equivalente gasolina ($/L)** | `1,03` | `0,87` | `0,55` | `0,62` | `0,61` | `0,68` | `0,56` | `0,57` |

*(Precios de referencia en Tabla 5: biomasa `17 $/t`, enzima `1.000 $/t`, H₂SO₄ `262 $/t`, NH₃ `300 $/t`, etanol `1.200 $/t`, biogás `1.210 $/t`, lignina `630 $/t`, rich-lignin `42 $/t`, CO₂ `38 $/t`, fertilizante `4,5 $/t`, vapor HP 40 bar `13,07 $/t`, vapor LP 3 bar `7 $/t`, agua `0,06 $/unidad`, electricidad `0,078 $/kWh`; LHV etanol `21,2 MJ/L`, metano `36,1 MJ/Nm³`, gasolina `32 MJ/L`).*

---

## 4. Aplicación Directa en Nuestro TFG

- **Justificación estratégica de la campaña multi-biomasa a 120.000 t b.s./año (Tomo I — Capacidad y Proceso):** La capacidad mínima viable ($C_{\min} = 80\text{--}88\ \text{kt/año}$ en mezcla y `30–49 kt/año` por fracción) y la inviabilidad demostrada de operar solo con hueso a pequeña escala (`15 kt/año`, `PI < 1`) justifican plenamente el diseño de nuestra planta en Loja para `120.000 t b.s./año` procesando en 3 campañas hueso (`B-1`), hoja (`B-2`) y madera de poda (`B-4`).
- **Parametrización exacta en ChemCAD (Apartado 5.3 y Anexos 7.1–7.2):** Proporciona de forma directa la selección termodinámica (`NRTL` + `SRK` + componentes NREL) y las especificaciones de diseño de las columnas (`SC-01` de 7 etapas, *beer column* de 22 platos a `0,97 bar`, rectificadora `Z-01` de 30 platos a `0,90 bar`, recuperadora Organosolv `Z-02` de 26 platos a `0,94 bar`, absorbedor de biogás `A-02` de 11 etapas a `10 bar` y *stripper* de CO₂ de 6 etapas a `1 bar`).
- **Base de cálculo de `R-02`, `TN-01`/`CR-01`, `R-03`/`BF-02` y `DA-01` en Python:** Sustenta las condiciones de fraccionamiento Organosolv (`180 °C`, `60 min`, S/L `1:8`, etanol `75 % v/v`, `1 % H₂SO₄`), la neutralización con `NH₃` para generar sulfato amónico valorizable, la arquitectura PSSF (`45 → 37 °C` en Jafari-Gohargan, adaptada a `50 → 35 °C` con *Ethanol Red* en nuestro proceso) y el diseño del digestor UASB `DA-01` (`37 °C`, eliminación de DQO del `90 %`).
- **Referencia de costes CAPEX/OPEX y sensibilidad económica (Tomo Económico):** Aporta un *benchmark* industrial completo por unidad de proceso (`75,74–77,0 M$` CAPEX para `160 kt/año`) para contrastar la estimación modular por correlaciones de Turton en nuestro TFG y fundamenta la sensibilidad crítica frente al coste eléctrico y precio del etanol.
