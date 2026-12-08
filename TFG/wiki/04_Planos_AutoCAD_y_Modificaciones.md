# 04 — Planos CAD, Presentaciones y Registro de Modificaciones (`ACC-01..ACC-09`)

[⬅ Ingeniería de Proceso](03_Ingenieria_Proceso_y_Balances.md) | [Índice del Segundo Cerebro](00_INDICE_SEGUNDO_CEREBRO.md) | [Siguiente: SCADA 3D y Bibliografía ➡](05_SCADA_3D_y_Bibliografia.md)

---

## 1. Mapa de Presentaciones (*Layouts*) en tu Archivo `.dwg`

> **Regla importante en memorias LaTeX:** En las memorias redactadas (`estudio_mercado2.tex`, `estudio_localizacion.tex`, `estudio_implantacion.tex`) **nunca se menciona el nombre del fichero `.dwg` ni el nombre interno de las pestañas/presentaciones**, usando únicamente *"Fuente: Elaboración propia mediante software CAD"*. Esta tabla es exclusivamente para tu control interno de trabajo.

| Pestaña / Layout | Tipo de Plano | Escala / Formato | Estado y Función en el TFG |
| :--- | :--- | :---: | :--- |
| **`D_bloques`** | Diagrama de Cajas y Bloques (BFD) | `S/E` (A3 horiz.) | **Actualizado.** Nivel conceptual de etapas (**sin intercambiadores de calor**). Incluye lavado con agua desmineralizada en `Filtración (F-01)`, `Adsorción (A-01)` antes de neutralización con $\text{NH}_3$, líneas C5/C6 separadas, `Decanter (CF-01)` previo a `Destilación`, `Tamices Moleculares (Zeolita 3A)` y `36 Vinazas` directas a `Digestor Anaerobio`. |
| **`MPRE`** | Diagrama Simbólico Base (Pre-PFD / P&ID) | `S/E` (A4/A1 horiz.) | **Actualizado.** Base simbólica `ISO 10628` a partir de la cual se derivan el PFD y el P&ID. Incorpora las **9 modificaciones críticas (`ACC-01..ACC-09`)**, incluidos los intercambiadores `E-04`, `E-03`, `E-01`, `E-05` (*reboiler*) y `E-06`. |
| **`Flujo`** | Diagrama de Flujo de Proceso (PFD) | `S/E` | Siguiente etapa a actualizar a partir de la topología ya corregida en `MPRE`. |
| **`P&D`** | Tuberías e Instrumentación (P&ID) | `S/E` | Siguiente etapa para volcar lazos `ISA-5.1` sobre la base corregida de `MPRE`. |
| **`Situación` / `Localizacion`** | Planos Geográficos Loja | Con escala | Exportados e integrados en `estudio_localizacion.pdf`. |
| **`Actividades` / `A3`** | Interrelación de Actividades (SLP) | `S/E` | **Cerrado.** 13 actividades rellenas (`SOLID`), 0 cortes de líneas y cajetín oficial UGR. |
| **`Espacios`** | Interrelación de Espacios (SLP) | `1:500` | **Cerrado.** 13 áreas a escala sobre contorno catastral rojo grueso de Loja ($24.637,2\text{ m}^2$). |
| **`auxiliares`** | Implantación General Preliminar | `1:500` | **Cerrado y sincronizado** con [plano_implantacion_parcela.pdf](../Implantacion/figuras/plano_implantacion_parcela.pdf) (`estudio_implantacion.pdf`). |

---

## 2. Trazabilidad Completa de las 9 Modificaciones Aplicadas (`ACC-01` a `ACC-09`)

| Código | Equipo / Zona | Qué se ha modificado en **`MPRE`** (Simbólico) | Qué se ha modificado en **`D_bloques`** (Cajas, sin intercambiadores) | Justificación Termodinámica y Química |
| :---: | :--- | :--- | :--- | :--- |
| **`ACC-01`** | `E-04` (Pretratamiento) | Insertado cambiador `E-04` ($128 \to 50\,{}^{\circ}\text{C}$) entre `R-01` y `F-01`. | *Omitido por criterio de diagrama de bloques (sin cambiadores).* | Evita flasheo violento de vapor a $1\text{ atm}$ y rotura térmica de telas filtrantes. |
| **`ACC-02`** | `F-01` (Filtración WIS) | Añadida línea de entrada `(46) Agua desmin. lavado (2:1)` en `F-01`. | Añadida flecha `Agua desmin. lavado (2:1)` entrando al bloque `Filtración`. | Arrastra $\text{H}_2\text{SO}_4$ e inhibidores retenidos en los poros de la torta WIS antes de enzimas/levaduras. |
| **`ACC-03`** | `A-01` $\to$ `TN-01` / `CR-01` | Líquido de `F-01` entra directo a `A-01` (carbón activo) y **después** pasa por neutralización `TN-01` ($\text{NH}_3$) y cristalizador `CR-01` ($(\text{NH}_4)_2\text{SO}_4$) antes de `BF-01`. | `9 Líquidos` va directo a `Adsorción` y después al bloque `Neutralización (NH3) y Cristalización` antes de `Fermentador C5`. | Si se neutraliza antes de `A-01` precipitan sales que colmatan el carbón; si no se neutraliza antes de `BF-01`, *E. coli* muere por acidez. |
| **`ACC-04`** | `BF-01` y `BF-02` | Separadas nítidamente la rama líquida C5 (`BF-01`, *E. coli*, $37\,{}^{\circ}\text{C}$, $96\text{ h}$) y la rama sólida C6 (`R-03` $\to$ `BF-02`, PSSF $52\text{ h}$). | Separadas y rotuladas explícitamente `Fermentador C5 (Pentosas)` y `Presacarificación -> SSF C6 (Hexosas)`. | *E. coli* ($96\text{ h}$, $37\,{}^{\circ}\text{C}$, $\text{pH } 6,8$) y *S. cerevisiae* ($48\text{ h}$, $35\,{}^{\circ}\text{C}$, $\text{pH } 4,8$) son cinéticamente incompatibles. |
| **`ACC-05`** | `E-03` / `BF-02` | Añadido cambiador de salto térmico `E-03` ($50 \to 35\,{}^{\circ}\text{C}$) entre `R-03` y `BF-02`. | Indicadas las temperaturas de etapa en cajas (`50 °C` presacarificación $\to$ `35 °C` SSF), sin cambiador. | *Cellic CTec2* actúa a $50\,{}^{\circ}\text{C}$, pero *S. cerevisiae* muere si se inocula sin enfriar previamente a $35\,{}^{\circ}\text{C}$. |
| **`ACC-06`** | `CF-01` (Pre-Destilación) | Insertado decanter centrífugo `CF-01` a la salida de `BF-02` **antes** de `Z-01` (renombrando el deshidratador de lodos de `DA-01` a `CF-02`). | Insertada caja `Decanter Lignina (CF-01)` entre `SSF` y `Destilación`. | Evita que la lignina residual insoluble atasque los platos y el hervidor `E-05` de la columna `Z-01`. |
| **`ACC-07`** | `E-05` (*Reboiler* `Z-01`) | Rotulado y verificado hervidor termosifón `E-05` en pie de `Z-01` con retorno de vapor + condensador `E-01` en cabeza. | *Omitido por criterio de diagrama de bloques (sin cambiadores).* | Aporta el flujo de vapor ascendente continuo (vapor LP $3\text{ bar}$ de `Q-01`) para rectificar el etanol. |
| **`ACC-08`** | `A-03A/B` (Zeolitas PSA) | Añadidas 2 columnas cíclicas de tamices moleculares `A-03A` y `A-03B` tras `D-01` hacia `(40) Bioetanol >99,5%`. | Añadida caja `Tamices Moleculares (Zeolita 3A)` tras `Divisor` produciendo `40 Bioetanol Anhidro (>99,5%)`. | Rompe el azeótropo etanol-agua ($\sim 93\% \to >99,5\%\text{ p/p}$) exigido por la norma `UNE-EN 15376`. |
| **`ACC-09`** | `DA-01` y `Q-01` | Vinazas de `Z-01` (vía enfriador `E-06`) directas a `DA-01` (biogás a `A-02` $\to$ `Q-01`), y torta de lignina de `CF-01` vía secador `S-02` a caldera `Q-01`. | `36 Vinazas` directa de `Destilación` a `Digestor Anaerobio` y `Torta lignina` de `CF-01` directa a `Caldera Cogeneración`. | Cierra la autosuficiencia térmica y eléctrica de la biorrefinería valorizando lignina residual y biogás. |

---

## Documentos Fuente Relacionados
- Hoja de cálculo de origen: [Plan_Modificaciones_AutoCAD_TFG.xlsx](../Plan_Modificaciones_AutoCAD_TFG.xlsx)
- Contexto extraído del antiguo Ap. 1.3: [contexto_apartado_1_3_equipos.md](../Implantacion/contexto_apartado_1_3_equipos.md)
