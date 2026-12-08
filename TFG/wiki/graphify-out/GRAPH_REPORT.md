# Graph Report - wiki  (2026-11-29)

## Corpus Check
- 18 files · ~22,000 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 85 nodes · 133 edges · 8 communities
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- HUB: Parámetros Iniciales (Mercado, Localización, Implantación)
- TFG Biorrefinería Oleícola (5 Tomos)
- HUB: Corrientes y Componentes (01..46)
- HUB: Diseño de Equipos y Ecuaciones
- 5. Estudio Técnico del Proceso
- HUB: Motor de Cálculo Python (Tuberías y Bombas)
- TOMO II: Planos (CAD)
- 7. Anexos de Cálculo (7.1..7.6)

## God Nodes (most connected - your core abstractions)
1. `HUB: Parámetros Iniciales (Mercado, Localización, Implantación)` - 16 edges
2. `HUB: Corrientes y Componentes (01..46)` - 15 edges
3. `HUB: Diseño de Equipos y Ecuaciones` - 15 edges
4. `TFG Biorrefinería Oleícola (5 Tomos)` - 13 edges
5. `5. Estudio Técnico del Proceso` - 11 edges
6. `TOMO I: Memoria y Anexos` - 10 edges
7. `HUB: Motor de Cálculo Python (Tuberías y Bombas)` - 10 edges
8. `TOMO II: Planos (CAD)` - 8 edges
9. `7. Anexos de Cálculo (7.1..7.6)` - 7 edges
10. `Wiki: 14_Estructura_Maestra_5_Tomos_TFG` - 6 edges
11. `5.5 Implantación y Distribución (SLP)` - 5 edges
12. `TOMO IV: Presupuestos y Economía` - 5 edges

## Surprising Connections (you probably didn't know these)
- `HUB: Corrientes y Componentes (01..46)` --maps_streams--> `Plano MPRE -> Flujo (PFD definitivo)`  [EXTRACTED]
  12_Lista_Maestra_Corrientes_y_Componentes.md → 04_Planos_AutoCAD_y_Modificaciones.md
- `HUB: Diseño de Equipos y Ecuaciones` --documents--> `Wiki: 08_Biblioteca_y_Fuentes_Externas`  [EXTRACTED]
  13_Formulario_Ecuaciones_de_Diseno.md → 08_Biblioteca_y_Fuentes_Externas.md
- `5.5 Implantación y Distribución (SLP)` --illustrates--> `Plano Implantación Parcela (auxiliares -> 13 áreas SLP)`  [EXTRACTED]
  02_Localizacion_y_Parcela_Loja.md → 04_Planos_AutoCAD_y_Modificaciones.md
- `HUB: Parámetros Iniciales (Mercado, Localización, Implantación)` --hub_reference--> `TFG Biorrefinería Oleícola (5 Tomos)`  [EXTRACTED]
  11_Datos_Maestros_Mercado_Localizacion_Implantacion.md → 14_Estructura_Maestra_5_Tomos_TFG.md
- `TFG Biorrefinería Oleícola (5 Tomos)` --documents--> `Wiki: 00_INDICE_SEGUNDO_CEREBRO`  [EXTRACTED]
  14_Estructura_Maestra_5_Tomos_TFG.md → 00_INDICE_SEGUNDO_CEREBRO.md
- `TFG Biorrefinería Oleícola (5 Tomos)` --documents--> `Wiki: 06_Hoja_Ruta_y_Pendientes`  [EXTRACTED]
  14_Estructura_Maestra_5_Tomos_TFG.md → 06_Hoja_Ruta_y_Pendientes.md

## Import Cycles
- None detected.

## Communities (8 total, 0 thin omitted)

### Community 0 - "HUB: Parámetros Iniciales (Mercado, Localización, Implantación)"
Cohesion: 0.17
Nodes (16): 1. Justificación, 3. Tamaño del Proyecto (Mercado), 4. Localización (Granada -> Loja), 5.5 Implantación y Distribución (SLP), HUB: Parámetros Iniciales (Mercado, Localización, Implantación), Base Operativa: 120.000 t b.s./año | 6.936 h/año | 17,30 t/h, Campañas: 867h B-1 | 2.312h B-2 | 3.757h B-4 | Stock 53.081 t, Composición Doble Base (Aspen vs Bruta: Hueso/Hoja/Madera) (+8 more)

### Community 1 - "TFG Biorrefinería Oleícola (5 Tomos)"
Cohesion: 0.19
Nodes (15): 2. Objeto y Alcance, 6. Planificación de Tareas, Pliego Condiciones Generales y Facultativas, Pliego Prescripciones Técnicas Particulares, Cuadro de Precios, Mediciones y Resumen Presupuesto, Estudio de Impacto Ambiental (GICA/AAI, Loja, PVA), TFG Biorrefinería Oleícola (5 Tomos), TOMO I: Memoria y Anexos (+7 more)

### Community 2 - "HUB: Corrientes y Componentes (01..46)"
Cohesion: 0.20
Nodes (12): 7.1 Anexo Balances de Materia y Energía, Propiedades ATEX/APQ y Materiales (Hastelloy C-276, AISI 316L), Corrientes 01-04, 06: Acondicionamiento (S-01, M-01, T-01), Corrientes 05, 07-10, 20, 22, 32-33, 44-46: Hidrólisis Ácida y C5, Corrientes 11-13, 16, 18-19, 21, 43: Organosolv y Lignina Pura, Corrientes 14-15, 37-39: Presacarificación Enzimática y SSF C6, Corrientes 34-36, 40-42: Destilación, Furfural y Deshidratación 3Å, Corrientes 25-31, 44w: Digestión Anaerobia, Biogás y CO2 (+4 more)

### Community 3 - "HUB: Diseño de Equipos y Ecuaciones"
Cohesion: 0.25
Nodes (11): 7.2 Anexo Diseño de Equipos, 5.4 Diseño de Equipos, Ecuaciones Mecánicas: ASME VIII Div. 1 (Espesores y Corrosión), Ecuaciones Calor y Secado: U·A·Ft·dTlm, Dittus-Boelter, Rankine 3MW, Ecuaciones Economía (OGP/Turton): Williams, CEPCI, C_BM, COM_d, VAN/TIR, Ecuaciones Reactores: CSTR, N-CSTR, PFR, Chrastil, RSM, Monod, UASB, Ecuaciones Separación: Rachford-Rice, Sigma, Fenske-Underwood, PSA, HUB: Diseño de Equipos y Ecuaciones (+3 more)

### Community 4 - "5. Estudio Técnico del Proceso"
Cohesion: 0.20
Nodes (11): 5. Estudio Técnico del Proceso, 5.1 Descripción del Proceso, 5.10 Servicios Auxiliares (Vapor 3MW / Q-01), 5.6 Instalaciones de la Planta, 5.8 Instrumentación y Control (ISA-5.1 / SCADA), 5.9 Abastecimiento y Saneamiento (EDARI), Bibliografía y Fuentes, Plano P&D (P&ID + Lazos ISA-5.1) (+3 more)

### Community 5 - "HUB: Motor de Cálculo Python (Tuberías y Bombas)"
Cohesion: 0.25
Nodes (9): 5.7 Tuberías, Bombas, Compresores y Cintas, Ecuaciones Hidráulica: Bernoulli, Darcy-Colebrook, Gas Compresible, NPSH, HUB: Motor de Cálculo Python (Tuberías y Bombas), modelo_bomba.py + digitalizacion_bombas.py (Curvas y NPSH), Calculo.py (Tuberías líquidos: Darcy-Colebrook + Brent), Bases SQLite (tfg.db, vapor.db, tuberias.db, bombas.db), Calculo_gas.py (Tuberías gas compresible: Biogás / CO2), Calculo_vapor.py (Vapor saturado/sobrecalentado 1D/2D) (+1 more)

### Community 6 - "TOMO II: Planos (CAD)"
Cohesion: 0.40
Nodes (6): 5.2 Diagrama de Bloques (D_bloques), Plano D_bloques (ACC-01..09 aplicado), Plano MPRE -> Flujo (PFD definitivo), Planos Situación y Emplazamiento (Loja), TOMO II: Planos (CAD), Wiki: 04_Planos_AutoCAD_y_Modificaciones

### Community 7 - "7. Anexos de Cálculo (7.1..7.6)"
Cohesion: 0.40
Nodes (5): 7.3 Anexo Instalaciones (CT 3.500 kVA / ATEX), 7.4 Anexo Tuberías y Bombas (Python), 7.5 Anexo Abastecimiento y Saneamiento, 7.6 Anexo Servicios Auxiliares, 7. Anexos de Cálculo (7.1..7.6)

## Knowledge Gaps
- **31 isolated node(s):** `Base Operativa: 120.000 t b.s./año | 6.936 h/año | 17,30 t/h`, `Campañas: 867h B-1 | 2.312h B-2 | 3.757h B-4 | Stock 53.081 t`, `Composición Doble Base (Aspen vs Bruta: Hueso/Hoja/Madera)`, `Localización: Granada 8,97 | Loja Brown-Gibson 0,3592 (24.637,2 m²)`, `Mercado: CNA 225 kt (6,96%) | Jackson/Massey | 1.200 $/t | 28,13 M€/año` (+26 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 31 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TFG Biorrefinería Oleícola (5 Tomos)` connect `Community 1` to `Community 0`, `Community 2`, `Community 3`, `Community 5`, `Community 6`?**
  _High betweenness centrality (0.494) - this node is a cross-community bridge._
- **What connects `Base Operativa: 120.000 t b.s./año | 6.936 h/año | 17,30 t/h`, `Campañas: 867h B-1 | 2.312h B-2 | 3.757h B-4 | Stock 53.081 t`, `Composición Doble Base (Aspen vs Bruta: Hueso/Hoja/Madera)` to the rest of the system?**
  _31 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `HUB: Parámetros Iniciales (Mercado, Localización, Implantación)` connect `Community 0` to `Community 1`, `Community 4`?**
  _High betweenness centrality (0.236) - this node is a cross-community bridge._
- **Why does `HUB: Corrientes y Componentes (01..46)` connect `Community 2` to `Community 1`, `Community 4`, `Community 6`?**
  _High betweenness centrality (0.225) - this node is a cross-community bridge._