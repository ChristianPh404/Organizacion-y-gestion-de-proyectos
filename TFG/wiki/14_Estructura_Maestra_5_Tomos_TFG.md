---
tipo: sintesis
area: proceso
estado: activo
actualizado: 2026-11-29
fuentes:
  - "F:/universidad/TFG/Fatima/TOMO 1 MEMORIA Y ANEXOS FÁTIMA CIFUENTES.pdf"
  - "F:/universidad/TFG/Fatima/TOMO 3 PLIEGO DE CONDICIONES FÁTIMA CIFUENTES.pdf"
  - "F:/universidad/TFG/Fatima/TOMO 4 PRESUPUESTOS FÁTIMA CIFUENTES.pdf"
  - "F:/universidad/TFG/Fatima/Estudio de Seguridad y Salud TFG Fátima Cifuentes.pdf"
  - "F:/universidad/TFG/Fatima/Estudio de impacto ambiental TFG Fátima Cifuentes.pdf"
---

# 14. Estructura Maestra del TFG en 5 Tomos (Modelo UGR — Referencia `TFG\Fatima`)

> **Propósito:** Organizar todo el Segundo Cerebro y el grafo de conocimiento Graphify alrededor de la **estructura oficial de 5 Tomos del Grado en Ingeniería Química (UGR)**, conectando cada capítulo y anexo con sus datos maestros, corrientes, ecuaciones de diseño, planos CAD y scripts Python.
>
> **Accesos directos a Hubs:** [11_Datos_Maestros_Mercado_Localizacion_Implantacion.md](11_Datos_Maestros_Mercado_Localizacion_Implantacion.md) · [12_Lista_Maestra_Corrientes_y_Componentes.md](12_Lista_Maestra_Corrientes_y_Componentes.md) · [13_Formulario_Ecuaciones_de_Diseno.md](13_Formulario_Ecuaciones_de_Diseno.md) · [09_Motor_Calculo_Python_y_Bases_Datos.md](09_Motor_Calculo_Python_y_Bases_Datos.md)

---

## TOMO I — Memoria y Anexos

| Capítulo | Título Oficial del Capítulo | Estado | Fichas de la Wiki / Fuentes Conectadas |
| :---: | :--- | :---: | :--- |
| **1** | **Justificación** | 🟢 Base lista | [01_Mercado_y_Capacidad.md](01_Mercado_y_Capacidad.md), `estudio_mercado2.tex` (RED III, valorización residuo olivar andaluz). |
| **2** | **Objeto y Alcance** | 🟢 Base lista | [00_INDICE_SEGUNDO_CEREBRO.md](00_INDICE_SEGUNDO_CEREBRO.md), [11_Datos_Maestros_Mercado_Localizacion_Implantacion.md](11_Datos_Maestros_Mercado_Localizacion_Implantacion.md) (`120.000 t b.s./año`, `6.936 h/año`). |
| **3** | **Tamaño del Proyecto** | 🟢 Cerrado | [01_Mercado_y_Capacidad.md](01_Mercado_y_Capacidad.md), [11_Datos_Maestros_Mercado_Localizacion_Implantacion.md](11_Datos_Maestros_Mercado_Localizacion_Implantacion.md) (`estudio_mercado2.pdf`, `B-5*`, Jackson-Black, Massey-Black). |
| **4** | **Localización** | 🟢 Cerrado | [02_Localizacion_y_Parcela_Loja.md](02_Localizacion_y_Parcela_Loja.md), [11_Datos_Maestros_Mercado_Localizacion_Implantacion.md](11_Datos_Maestros_Mercado_Localizacion_Implantacion.md) (`estudio_localizacion.tex`, Granada `8,97`, Loja Brown-Gibson `0,3592`). |
| **5** | **Estudio Técnico del Proceso** | 🟡 En curso | Desglosado en `5.1` a `5.10` (tabla siguiente). |
| **6** | **Planificación de Tareas de Ejecución del Proyecto** | ⚪ Pendiente | Cronograma de ingeniería, obra civil, montaje y puesta en marcha (Gantt / PERT, 17 empleados). |
| **7** | **Anexos de Cálculo (`7.1` a `7.6`)** | 🟡 En curso | Desglosado en `7.1` a `7.6` (hojas de cálculo, simulaciones Aspen/Python y hojas de especificación). |
| **—** | **Bibliografía** | 🟢 En marcha | [05_SCADA_3D_y_Bibliografia.md](05_SCADA_3D_y_Bibliografia.md), [08_Biblioteca_y_Fuentes_Externas.md](08_Biblioteca_y_Fuentes_Externas.md), `library.bib`. |

### Desglose del Capítulo 5 — Estudio Técnico del Proceso

| Apartado | Contenido | Estado | Ficha Maestra / Herramienta |
| :---: | :--- | :---: | :--- |
| **5.1** | **Descripción del proceso seleccionado** | 🟢 Definido | [03_Ingenieria_Proceso_y_Balances.md](03_Ingenieria_Proceso_y_Balances.md), [10_Ingesta_Seminario2_y_Reactores.md](10_Ingesta_Seminario2_y_Reactores.md) |
| **5.2** | **Diagrama de bloques del proceso** | 🟢 Cerrado | [04_Planos_AutoCAD_y_Modificaciones.md](04_Planos_AutoCAD_y_Modificaciones.md) (`D_bloques` en `Fatima.dwg`) |
| **5.3** | **Balances de materia y energía globales y por unidad** | 🟡 En curso | [12_Lista_Maestra_Corrientes_y_Componentes.md](12_Lista_Maestra_Corrientes_y_Componentes.md) (Corrientes `01..46`, doble base química) |
| **5.4** | **Diseño de equipos** | 🟡 En curso | [13_Formulario_Ecuaciones_de_Diseno.md](13_Formulario_Ecuaciones_de_Diseno.md), [10_Ingesta_Seminario2_y_Reactores.md](10_Ingesta_Seminario2_y_Reactores.md) (reactores, flash, centrífugas, columnas, intercambiadores, ASME VIII) |
| **5.5** | **Implantación y distribución de equipos e instalaciones** | 🟢 Cerrado | [02_Localizacion_y_Parcela_Loja.md](02_Localizacion_y_Parcela_Loja.md), [11_Datos_Maestros_Mercado_Localizacion_Implantacion.md](11_Datos_Maestros_Mercado_Localizacion_Implantacion.md) (`estudio_implantacion.pdf`, 13 áreas SLP) |
| **5.6** | **Instalaciones de la planta** | ⚪ Pendiente | Obra civil, naves, CT `3.500 kVA`, alumbrado, PCI, zonas ATEX y cubetos APQ (`APQ-01`, `APQ-05`, `APQ-06`). |
| **5.7** | **Tuberías y bombas de proceso (incl. compresores, cintas, tornillos)** | 🟡 Motor listo | [09_Motor_Calculo_Python_y_Bases_Datos.md](09_Motor_Calculo_Python_y_Bases_Datos.md), [13_Formulario_Ecuaciones_de_Diseno.md](13_Formulario_Ecuaciones_de_Diseno.md) (`Calculo.py`, `Calculo_gas.py`, `modelo_bomba.py`, `tfg.db`) |
| **5.8** | **Instrumentación y control de la instalación** | 🟡 Base lista | [03_Ingenieria_Proceso_y_Balances.md](03_Ingenieria_Proceso_y_Balances.md), [05_SCADA_3D_y_Bibliografia.md](05_SCADA_3D_y_Bibliografia.md) (`ISA-5.1`, DCS, SCADA 3D, Seborg) |
| **5.9** | **Abastecimiento y saneamiento de aguas de la planta** | 🟡 Datos base | [11_Datos_Maestros_Mercado_Localizacion_Implantacion.md](11_Datos_Maestros_Mercado_Localizacion_Implantacion.md) (acometida $\varnothing 200$ `4,2 bar` `12 L/s` + EDARI / `DA-01` / `CF-02`) |
| **5.10** | **Servicios auxiliares** | 🟡 Datos base | Caldera `Q-01` + turbina contrapresión `3,0 MW`, vapor HP (`119,43 t/h`) / LP, agua refrigeración, aire comprimido, GLP `15 m³`, `Calculo_vapor.py`. |

### Desglose del Capítulo 7 — Anexos del Tomo I

- **7.1 Anexos de Balances de Materia y Energía** $\to$ Corrientes `01..46` por campaña (`B-1`, `B-2`, `B-4`) y envolvente `B-5*`.
- **7.2 Anexos de Diseño de Equipos** $\to$ Memoria de cálculo y hojas de especificación (reactores `R-01..03`, `BF-01..02`, `DA-01`, flash `V-101`, filtros `F-01/02`, centrífugas `C-01`/`CF-01/02`, columnas `Z-01`/`TKR-01`/`D-01`/`A-01..03`, intercambiadores `E-01..06`).
- **7.3 Anexos de Instalaciones de la Planta** $\to$ Cálculos eléctricos (CT `3.500 kVA`), PCI, APQ/ATEX y tratamiento de agua desmineralizada.
- **7.4 Anexos de Tuberías y Bombas de Proceso** $\to$ Tablas de dimensionamiento generadas por `F:\universidad\TFG\Programacion` (`7.4.1` Tuberías, `7.4.2` Bombas, compresores y transporte de sólidos).
- **7.5 Anexos de Abastecimiento y Saneamiento** $\to$ Red de agua potable/proceso (`7.5.1`) y red de saneamiento / EDARI (`7.5.2`).
- **7.6 Anexos de Servicios Auxiliares** $\to$ Vapor y caldera `Q-01`, aire comprimido, nitrógeno/inertización ATEX, frío/refrigeración.

---

## TOMO II — Planos

Gestionados en `F:\universidad\4º\proyectos\Organizacion y gestion de proyectos\Planos_DWG\Fatima.dwg` (ver [04_Planos_AutoCAD_y_Modificaciones.md](04_Planos_AutoCAD_y_Modificaciones.md)):
1. **Situación y Emplazamiento** (Granada / P.I. San Isidro, Loja — Parcela `0032503VG0103C0000QR`).
2. **Distribución en Planta / Implantación General** (`auxiliares` $\to$ `plano_implantacion_parcela.pdf`, 13 áreas SLP, viales, 6 pasos de cebra, `P.R.E.`).
3. **Diagrama de Bloques (`D_bloques`)** — Cerrado con `ACC-01..09`.
4. **Diagrama de Flujo de Proceso (`MPRE` $\to$ `Flujo` / PFD)** — Base `MPRE` actualizada; pendiente trasladar a `Flujo` definitivo.
5. **Diagrama de Tuberías e Instrumentación (`P&D` / P&ID)** — Con lazos `ISA-5.1`.
6. **Planos de Instalaciones y Equipos Principales** (alzado de equipos clave, PCI, zonas ATEX, redes de agua/vapor).

---

## TOMO III — Pliego de Condiciones

Estructura siguiendo `TOMO 3 PLIEGO DE CONDICIONES FÁTIMA CIFUENTES.pdf`:
1. **Objeto.**
2. **Pliego de Condiciones Generales:** Disposiciones generales, Disposiciones facultativas (normativa, dirección facultativa, responsabilidades, entrega/recepción) y Condiciones económicas.
3. **Pliego de Prescripciones Técnicas Particulares:** Materiales (AISI 316L, Hastelloy C-276 en `R-01`, hormigón HA-30), equipos de proceso, tuberías/bombas, instalaciones eléctricas/ATEX/APQ, instrumentación y pruebas hidráulicas/puesta en marcha.

---

## TOMO IV — Presupuestos y Evaluación Económica

Estructura siguiendo `TOMO 4 PRESUPUESTOS FÁTIMA CIFUENTES.pdf` y [13_Formulario_Ecuaciones_de_Diseno.md](13_Formulario_Ecuaciones_de_Diseno.md):
1. **Justificación de Precios:** Correlaciones de costes base (Smith / Turton) + actualización por **CEPCI** + coste de módulo desnudo (**Guthrie / Turton $C_{BM}$**) + precios unitarios de obra civil.
2. **Cuadro de Precios / Listado de Materiales Valorado.**
3. **Precios Descompuestos.**
4. **Presupuesto y Mediciones** (por capítulos: obra civil, equipos, tuberías/bombas, instrumentación, instalaciones, seguridad).
5. **Resumen de Presupuesto y Viabilidad Económica** (FCI, TCI, $\text{COM}_d$, ingresos `28,13 M€/año`, VAN, TIR y Payback).

---

## TOMO V — Estudios con Entidad Propia

1. **Estudio de Seguridad y Salud (ESS):**
   - Objetivos y alcance (RD 1627/1997).
   - **Fichas de Datos de Seguridad (FDS)** de reactivos y productos: Etanol (`ATEX`, `APQ-01`), $\text{H}_2\text{SO}_4$ (`APQ-06`), $\text{NH}_3$ anhidro (`APQ-04/05`), Furfural, Ácido acético, Biometano (`ATEX`), $\text{CO}_2$, Lignina en polvo (`ATEX Zona 21/22`), *Cellic CTec2*.
   - Evaluación de riesgos en fase de construcción y explotación (HAZOP / Storch de Gracia), EPIs, señalización y plan de emergencia (`P.R.E.`).
2. **Estudio de Impacto Ambiental (EIA):**
   - Marco jurídico (España, UE — RED III / DEI, Andalucía — GICA / AAI).
   - Descripción del proyecto y acciones impactantes (emisiones `Q-01`, olores `DA-01`, vertidos EDARI, ruido molienda `450 kW`, tráfico pesado A-92).
   - Inventario ambiental (Loja / Poniente Granadino, MASb `051.040`).
   - Identificación y valoración de impactos, medidas preventivas/correctoras y Programa de Vigilancia Ambiental (PVA).
