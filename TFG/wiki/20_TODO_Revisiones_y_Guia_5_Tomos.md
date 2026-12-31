---
tipo: todo_revisiones
area: gestion_tfg
estado: activo
actualizado: 2026-12-31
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

### Auditoría Interactiva de Citas (*Citations Viewer* — App de Escritorio Antigravity)
- [ ] **Pendiente de abrir en la app de escritorio de Antigravity** *(en Antigravity IDE los enlaces `sidecar://` no son clicables ni abren el panel lateral)*.
  - **Cómo abrirlo más adelante:**
    1. Abrir esta misma conversación (`203f2cda-3544-44cf-b2a0-d13c0ba4f00f`) desde la **app de escritorio de Antigravity**.
    2. Hacer clic en el enlace del panel: `sidecar://scientific-literature/citations_viewer/ui.html` (o pedir *"abre el Citations Viewer con la auditoría ya cargada"*).
    3. Revisar las dos pestañas (**Bibliography** y **Claims**) y marcar con *Reviewed* cada referencia/afirmación contrastada.
  - **Qué ya está ejecutado y guardado** en `C:\Users\chris\.gemini\antigravity\brain\203f2cda-3544-44cf-b2a0-d13c0ba4f00f\`:
    - `manuscript.pdf` (`tomo1_memoria.pdf`, 142 pp.), `extraction.json` (73 referencias, 231 citas), `verification.json` y `fact_check.json` (255 afirmaciones comprobadas).
    - **12 artículos completos** emparejados desde `TFG/Articulos/` y acceso abierto (`ref-25`, `ref-29`, `ref-36`, `ref-40`, `ref-42`, `ref-53`, `ref-56`, `ref-61`, `ref-62`, `ref-63`, `ref-64`, `ref-72`).
    - Resultados: **45 `Supported`**, **54 `Inconclusive`** y **156 `No full text`** (libros, leyes y normas).
  - **Qué queda por revisar en el visor:**
    - Revisar manualmente las **54 afirmaciones `Inconclusive`** (en especial atribuciones en bloque como `75 % / 25 %` de poda en `Romero-García 2014`, radio `< 60 km` vs `65 km` en `Ronda 2027` y `N_teor = 30` en `Jafari-Gohargan 2026`).
    - Subir desde el propio visor los PDFs que falten (p. ej., `Cuevas2021` ya corregido, `ref-13` Chrastil, `ref-65` Saeman) si se desea re-evaluarlos automáticamente.
    - *(Opcional)* Re-ejecutar `check_existence.py` tras las correcciones de `Veloso2026` y `Cuevas2021` en `Referencias.bib` para confirmar que ambos pasan a `Correct`.

### Checklist de Revisión Pre-Entrega (Tomos I–V)
- [ ] **Tomo I — Nueva subsección pendiente (*Flexibilidad Térmica y Soportación de Tuberías*):** *(no mezclada todavía en `capitulo5_estudio_tecnico.tex`; revisar con calma antes de redactarla)*:
  - Aclarar alcance normativo: **`ASME B31.3`** (proceso y flexibilidad §319), **`API 610` / `ISO 13709`** (cargas admisibles en boquillas de bombas centrífugas críticas, Tabla 5) y nota europea (`RD 809/2021` + `ITC EP-01` / `EN 13480` / `PED 2014/68/UE` para legalización en España).
  - Cribado simplificado (`ASME B31.3 §319.4.1`): $D\,y/(L-U)^2 \le 208{,}3\;\text{mm/m}^2$ para separar líneas **críticas** (`CL-VP` vapor HP 25 bar / 224 °C y LP 3 bar / 134 °C; `CL-OR` Organosolv `R-02 → V-101` a 180 °C en `AISI 316L` con $\alpha \approx 16{,}5\times 10^{-6}\;\text{K}^{-1}$; `CL-AC` `R-01 → E-04` a 128 °C; `CL-ET` `Z-01`/`Z-02`/`A-03A/B` a 100–115 °C) de líneas frías/templadas (`CL-SL`, `CL-BG`, agua).
  - Incluir en el **Anexo 7.4 (Tuberías y Bombas)** al menos un ejemplo numérico completo (dilatación libre $\Delta L = \alpha L \Delta T$, lira de dilatación en U / trazado L–Z, esfuerzos sostenidos $S_L \le S_h$ y de expansión $S_E \le S_A$, anclajes/guías/patines/muelles y comprobación en boquillas `API 610` de bombas calientes: Organosolv, fondos `Z-01`/`Z-02` y BFW `TK-08 → Q-01`).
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

---

## 4. Matriz Maestra de Validación y Trazabilidad del TFG

> **Criterio de confianza:** Cada bloque técnico del TFG lleva su estado explícito para saber en todo momento qué está blindado frente al tribunal y qué depende de validación pendiente.
> - **`VERIFICADO`**: cálculo cerrado + fuente primaria/normativa o software contrastado.
> - **`PROVISIONAL`**: orden de magnitud o parámetro de literatura pendiente de contraste en ChemCAD / CFD / presupuesto real.
> - **`PENDIENTE`**: bloque aún por redactar o modelar en Tomos II–V.

| Bloque / Entregable | Estado | Fuente Primaria / Evidencia | Punto Débil o Acción para Cerrar |
| :--- | :---: | :--- | :--- |
| Balances de materia y energía (50 equipos, `B-1`/`B-2`/`B-4`) | **`VERIFICADO`** | `tfg.db`, `anexo7_1_balances.tex`, `auditoria_equipos.html` | Mantener `tfg.db` sincronizado tras validar columnas en ChemCAD. |
| Dimensionamiento geométrico de equipos y envolvente `B-1`/`B-2`/`B-4` | **`VERIFICADO`** | `anexo7_2_diseno_equipos.tex`, `diseno_equipos.py` | Confirmar diámetros/áreas de `Z-01`, `Z-02`, `E-03`, `E-04`, `E-06` en ChemCAD. |
| Implantación SLP en parcela catastral de Loja (`24.637,2 m²`) | **`VERIFICADO`** | `estudio_implantacion.tex`, `capitulo5_estudio_tecnico.tex` | Actualizar el plano gráfico de implantación con Áreas 2/7/8 reajustadas. |
| Tren PSSF segregado (`R-03 → E-03 → BF-02`) y lazos P&ID | **`VERIFICADO`** | `capitulo5_estudio_tecnico.tex`, `anexo7_2_diseno_equipos.tex` | Completar simulaciones CFD de `R-03` y `BF-02` para confirmar mezcla y par. |
| Reología Herschel-Bulkley y CFD hidrodinámico (`R-03`, `BF-02`) | **`PROVISIONAL`** | `TFG/CFD/*.sat`, `19_Simulacion_CFD_Biorreactor_PSSF.md` | Ejecutar corridas locales en Autodesk CFD 2027 y análisis de sensibilidad ($\tau_0, K, n$). |
| Rigor termodinámico de columnas (`Z-01`, `Z-02`) e intercambiadores | **`PROVISIONAL`** | Fenske–Underwood–Gilliland / McCabe–Thiele (`Anexo 7.2`) | Validar perfiles etapa a etapa y $\Delta T_{\text{lm}}$ en **ChemCAD** (NRTL/UNIQUAC). |
| Planos constructivos AutoCAD (`Tomo II`) | **`PROVISIONAL`** | `Diagrama_de_flujo.pdf`, `TFG.dwg` | Aplicar `M-01 → Q-02`, `NÚMERO DE PLANO: 06` y unificar tags de pretratamiento. |
| Pliego de Condiciones (`Tomo III`) | **`PENDIENTE`** | Guión en `14_Estructura_Maestra_5_Tomos_TFG.md` | Redactar usando cláusulas base de `Pliego de condiciones.pdf` sin normativa derogada. |
| Presupuestos y Evaluación Económica (`Tomo IV`) | **`PENDIENTE`** | Guión en `14_Estructura_Maestra_5_Tomos_TFG.md` | Pedir/estimar partidas reales (PEC vs PBL, sin duplicar obra civil/RCD). |
| ESS, EGRCD y EsIA Andaluz (`Tomo V`) | **`PENDIENTE`** | `seminario_revision_ess_egrcd.pdf`, `Ley 7/2007 GICA` | Aplicar checklist de la Sección 1 (presupuesto ESS propio, LER con `*`, planos acotados). |
| Auditoría de citas y bibliografía (`Tomo I`) | **`PROVISIONAL`** | `Referencias.bib` + `Citations Viewer` (73 refs / 12 PDFs) | Corregidos `Veloso2026` y `Cuevas2021`; pendiente revisar las 54 afirmaciones `Inconclusive` en la app de Antigravity. |
| Análisis de flexibilidad térmica de tuberías (`Cap. 5` / `Anexo 7.4`) | **`PENDIENTE`** | `ASME B31.3 §319`, `API 610`, `RD 809/2021` | Sin redactar aún en `capitulo5_estudio_tecnico.tex`; revisar cribado de `CL-VP`/`CL-OR`/`CL-AC`/`CL-ET` y ejemplo numérico de lira + boquillas. |

---

## 5. Registro de Errores Corregidos y Acciones Preventivas

| Fecha | Error / Inconsistencia Detectada | Acción Correctiva Aplicada | Regla Preventiva (`.agents/rules/tfg_invariantes.md`) |
| :--- | :--- | :--- | :--- |
| 2026-12 | Motor de biometano nombrado `M-01` (confusión con mezcladores `M-XX`). | Renombrado a **`Q-02`** en 12 archivos (Tomo I, auditorías, wiki). | `Q-02` congelado como código único de motores CHP; falta reflejar en `TFG.dwg`. |
| 2026-12 | `CTW-01` agrupado implícitamente y `DA-01` (`6 × 2.455 m³`) excedía la huella original de Área 8. | Separado `CTW-01` como equipo 50 y reajustadas Áreas 2 (`4.400`), 7 (`3.000`) y 8 (`3.300 m²`) + protocolo anti-autoignición en poda (`6 m`). | Validar siempre huella neta + pasillos frente a la superficie asignada en `estudio_implantacion.tex`. |
| 2026-12 | `E-03` citado como carcasa y tubos en Cap. 5 vs placas/espiral en Anexo 7.2; nota antigua con `50→35 °C` dentro de `BF-02`. | Corregido `E-03` a placas de canal ancho/espiral, unificado agitador de `R-03` y añadida justificación `R-03 → E-03 → BF-02`. | Tren PSSF segregado y tipología de `E-03` congelados como invariantes. |
| 2026-12 | Separador decimal `.` en Autodesk CFD 2027 (Windows ES) convirtió `0.42` en `4,2E+01` (`42`). | Corregido a **`0,42`** (coma decimal) y añadidos `k` y $c_p$ positivos en `R-03-slurry`. | Verificar siempre la notación científica en el Material Editor de CFD antes de lanzar `Solve`. |
| 2026-12 | 404 en GitHub Pages para `Diagrama_de_flujo.pdf` al no estar copiado en `pages.yml`. | Añadido `TFG/Diagramas/Diagrama_de_flujo.pdf` al workflow `.github/workflows/pages.yml`. | Todo PDF nuevo enlazado desde el portal debe añadirse a `pages.yml`. |
| 2026-12 | `Veloso2026` con iniciales erróneas (`A. C. A.` en vez de `I. I. K.`) y `Cuevas2021` con título/revista/DOI erróneos en `Referencias.bib`. | Corregidos ambos en `Referencias.bib` contra los PDFs reales de `TFG/Articulos/` y recompilado `tomo1_memoria.pdf` (`biber=0`). | Validar siempre la bibliografía con `citation-checker` / *Citations Viewer* antes de cerrar cada tomo. |
