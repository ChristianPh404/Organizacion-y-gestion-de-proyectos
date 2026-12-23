---
tipo: todo_revisiones
area: gestion_tfg
estado: activo
actualizado: 2026-12-23
fuentes:
  - "../../Revision_de_proyectos_y_busqueda_de_proyectos/seminario_revision_ess_egrcd.pdf"
  - "../../Revision_de_proyectos_y_busqueda_de_proyectos/Proyecto biomasa/"
  - "../../Revision_de_proyectos_y_busqueda_de_proyectos/Documento ambiental_20260115_002.pdf"
---

# 20 — TODO / Revisiones y Guía de Aprovechamiento para los 5 Tomos del TFG

[⬅ Hoja de Ruta y Pendientes](06_Hoja_Ruta_y_Pendientes.md) | [Estructura Maestra 5 Tomos](14_Estructura_Maestra_5_Tomos_TFG.md) | [Índice del Segundo Cerebro](00_INDICE_SEGUNDO_CEREBRO.md)

> **Propósito:** Centralizar las **tareas pendientes (`TODO`), revisiones cruzadas** y todo el material aprovechable de los proyectos reales auditados en el seminario (*3.ª caldera de biomasa — Villalonquéjar, Burgos* y *Documento Ambiental BAT Villarino — MITECO*), junto con los errores detectados que **no deben repetirse** en el TFG de la Biorrefinería Oleícola en Loja.

---

## 1. TODO / Revisiones Abiertas del TFG

### Planos y CAD (`TFG.dwg` / Tomo II)
- [ ] Renombrar etiqueta **`M-01` → `Q-02`** (Motores CHP a biometano) en `TFG.dwg` y actualizar la leyenda de equipos (`Q-XX`: `Q-01` caldera + `Q-02` CHP; eliminar duplicado en `M-XX`).
- [ ] Cambiar **`NÚMERO DE PLANO: X`** por **`06`** en el cajetín del Plano 06 (`Diagrama_de_flujo.pdf`) y actualizar fecha del cajetín.
- [ ] Unificar tags de pretratamiento entre plano y memoria/auditoría: plano (`AS-01`, `T-02`/`T-03`, `TR-01`) vs memoria (`AST-01`, `ML-01A/B`, `CRB-01`).
- [ ] Verificar que **cada cajetín tenga un código único idéntico al índice** y escalas reales (evitar el error `ESS_01` repetido en 8 planos y `1/2000` en detalles genéricos).
- [ ] Reflejar visualmente el reajuste de superficies de **Áreas 2 (`4.400 m²`), 7 (`3.000 m²`) y 8 (`3.300 m²`)** en el plano de implantación de Loja.

### SCADA 3D y Simulación
- [ ] Actualizar la escena 3D de `TFG/SCADA_Biorrefineria/index.html` cuando se cierren los balances en **ChemCAD** (sustituir caldera+turbina única antigua en `Q-01` por `Q-01` + `Q-02` + `CY-01`/`DS-01`/`FM-01` + `CTW-01`).
- [ ] Probar el envío automático del formulario **FormSubmit** desde GitHub Pages (`Sugerencias` y `Revisión Tutor`) y pulsar *Activate Form* en `pphchristiann@gmail.com`.

### Checklist de Revisión Pre-Entrega (Tomos I–V)
- [ ] **Tomo I (`5.6` / `5.10` / `7.3` / `7.6`):** justificar `RD 809/2021` (`ITC EP-01`), `RSCIEI`, `REBT`/`ATEX` y `RD 1042/2017`.
- [ ] **Tomo II:** códigos de cajetín únicos e idénticos al índice; escalas reales; planos de obra incluidos.
- [ ] **Tomo III (Pliego):** cláusulas de obra civil, caldera, BT/ATEX, PCI y pruebas OCA sin normativa derogada ni referencias a otras CCAA.
- [ ] **Tomo IV (Presupuesto):** PEC y PBL (con IVA) correctamente diferenciados; sin duplicidades Cap. Obra Civil vs RCD; precios realistas de SyS y RPs.
- [ ] **Tomo V (ESS):** presupuesto propio **dentro** del tomo (`~1,5–2,5 %` del PEM), plano de implantación de obra acotado sobre parcela de Loja (casetas, vallado, extintores, `P.R.E.` y zonas Anexo II), curva mensual real de trabajadores y `Reglamento (UE) 2016/425`.
- [ ] **Tomo V (EGRCD):** actualizado a `Ley 7/2022` + normativa andaluza (`Ley 7/2007 GICA` + `Decreto 73/2012`), códigos LER con `*`, canon de planta y RPs valorados, plano propio acotado y cronograma de retiradas.

---

## 2. Qué Aprovechar de `Proyecto biomasa/` y `BAT Villarino` (por Tomo)

> **Fuentes:** `Revision_de_proyectos_y_busqueda_de_proyectos/Proyecto biomasa/` (*3.ª caldera de biomasa 4,9 MW*, Villalonquéjar, Burgos — Alpha Syltec, mar. 2022) y `Documento ambiental_20260115_002.pdf` (*BAT Villarino*, MITECO, nov. 2025, esp. **Anexo 5** pp. 379–381).  
> *(Se excluye la parte de metodología EsIA ya tratada en la Parte II del seminario, salvo las referencias andaluzas al final).*

### TOMO I — Memoria y Anexos (esp. `5.6`, `5.10`, `7.3` y `7.6`)
- **Memoria justificativa normativa (`Indice global y memoria.pdf`, aptdo. `4`):**
  - `4.5`: **Reglamento de Equipos a Presión (`RD 809/2021` + `ITC EP-01`)** → aplicable directamente a `Q-01` (25 bar / 18,7 MWth), inspecciones periódicas, seguridad y obligaciones.
  - `4.8`: **RSCIEI** → caracterización industrial, sectorización, evacuación y dotación PCI (base para **Aptdo. 5.6** y **Anexo 7.3**).
  - `4.6` (esp. `4.6.9` zonas clasificadas ATEX) y `4.10.2`: **REBT** y **`RD 1042/2017`** (emisiones de instalaciones de combustión medianas) → norma exacta para `Q-01` + `CY-01`/`DS-01`/`FM-01`.
- **Manejo de biomasa y caldera (`Indice global y memoria.pdf`, `2.6.2–2.6.6`):** vocabulario técnico y criterios reales de silo con suelo móvil, transporte de astilla, evacuación y tratamiento de humos (`SL-01..03` y `Q-01`).
- **Modelos de Anexos de Cálculo (`Anexos.pdf`):** Anexo I (instalación térmica de biomasa → **Anexo 7.6**), Anexo II (eléctrica BT → **Anexo 7.3**, CT `3.500 kVA`) y Anexo III (obra civil/silo/bancadas → **Anexo 7.3**).

### TOMO II — Planos
- **Series profesionales (`PLANOS.pdf`, índice p. 4):** `ST`, `URB`, `IMP`, `OC`, `BT`, `PCI`, `TER`, `FON`/`SAN`, `AC` y **`COO` (coordinación de instalaciones y vistas 3D)**.
- **Vistas 3D y secciones de coordinación (`COO.01–04`):** estándar visual de referencia para instalaciones, racks de tuberías y equipo detallado.

### TOMO III — Pliego de Condiciones
- **`Pliego de condiciones.pdf` (285 págs.):** cláusulas base para **Prescripciones Técnicas Particulares**:
  - Obra civil industrial (soleras con fibra, muros de hormigón armado, cimentación de silos y bancadas).
  - Calderas de biomasa, tuberías de vapor/agua sobrecalentada, aislamiento, válvulas y pruebas hidráulicas.
  - BT, ATEX, PCI y **protocolos de legalización/ensayos ante OCA** (ver `PRESUPUESTO.pdf`, `05.01–05.02`: partículas, gases, HCl, HF y COT en chimenea, *as-built* y boletines).

### TOMO IV — Presupuestos y Evaluación Económica
- **Descripciones y partidas de obra civil e instalaciones (`PRESUPUESTO.pdf`):** Cap. `02` (excavaciones `02.01.03`/`02.02.03`, solera armada `02.01.05`, muros de silo `02.03.03`), Cap. `04` (control de calidad) y Cap. `05` (legalizaciones y pruebas de caldera).
- **Precios unitarios realistas de residuos (`BAT Villarino`, Anexo 5, pp. 379–381):** envases (`25–50 €/m³`), RAEE `20 01 36` (`48,98 €/m³`) y tierras contaminadas `17 05 03*` (`1.329,51 €/m³`).
- **Errores a evitar:** no usar precios obsoletos del `Cap. 06` (`0,15 %` PEM; botas `7 €`, cascos `0,57 €`, reconocimiento `18,70 €`), no mezclar clasificación manual con canon de planta (`03.02`), no duplicar carga de escombros entre Cap. 02 y Cap. 03, y cuadrar el plazo (5 vs 6 meses).

### TOMO V — Estudios con Entidad Propia (ESS y EGRCD)
- **ESS (`ESS.pdf`):** aprovechar la estructura (Memoria + 8 anexos de evaluación + procedimientos del Pliego Anexo I) y justificar expresamente el **art. 4.1 del `RD 1627/1997`**. Actualizar normativa (**Reglamento (UE) 2016/425**, **REBT `ITC-BT-18`**, **`UNE-EN 3-7`**) y valorar agentes químicos/biológicos reales de la biorrefinería (etanol ATEX, $\text{H}_2\text{SO}_4$, $\text{NH}_3$, furfural, polvo de biomasa/lignina, esporas, humos de soldadura).
- **EGRCD (`EGRCD.pdf` + `BAT Villarino` Anexo 5):** aprovechar el esquema de Niveles I/II y prescripciones, pero **obligatoriamente actualizado** a:
  - **Estatal:** `Ley 7/2022`, `Decisión 2014/955/UE` (LER con `*`), `RD 105/2008` (arm. con `Ley 7/2022`), `RD 646/2020`, `RD 1055/2022`, `RD 553/2020` (e-SIR), `RD 208/2022` (garantías), `RD 679/2006` y `RD 396/2006`.
  - **Andalucía:** **`Ley 7/2007` (GICA)** y **`Decreto 73/2012`** (Reglamento de Residuos de Andalucía) — *nunca citar normas de otras CCAA como la Orden 2690/2006 CAM*.

---

## 3. Referencias de EsIA Reales en Andalucía (Guía para el TFG en Loja)

Para el EsIA autonómico (`Ley 7/2007 GICA` + `AAI`) de la biorrefinería oleícola:
1. **Nuevo Complejo de Producción de Biocombustibles 2G (*Proyecto Verde / Andalucía Advanced Biofuels*) — Cepsa/Moeve y Bio-Oils en Palos de la Frontera (Huelva):** referencia directa para gran biorrefinería 2G (emisiones, agua recuperada, Red Natura 2000 y PVA).
2. **Planta de Biometano de Alhendín (Granada, exp. `AAI/GR/114`)** y **Planta de Biometanización de Alcalá la Real (Jaén):** referencias cercanas en entorno olivarero (digestión anaerobia, *upgrading* de biogás, olores, lodos/digerido y tramitación andaluza).
