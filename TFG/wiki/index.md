---
tipo: indice
proyecto: TFG-Biorrefineria-Oleicola
actualizado: 2026-12-14
---

# Índice Orientado a Contenido (`index.md`)

> Punto de entrada rápido para agentes LLM y lectura humana (patrón Karpathy LLM Wiki). Para el resumen ejecutivo de cifras invariables, ver [00_INDICE_SEGUNDO_CEREBRO.md](00_INDICE_SEGUNDO_CEREBRO.md).

## Acceso Directo — Fichas Maestras de Referencia Rápida
- [19_Simulacion_CFD_Biorreactor_PSSF.md](19_Simulacion_CFD_Biorreactor_PSSF.md) — **Guía CFD del biorreactor PSSF (`BF-02`):** geometría real ($9+1\times 436{,}2\text{ m}^3$, $D=6{,}32\text{ m}$, $H=13{,}90\text{ m}$), reología *Herschel-Bulkley*, flujo paso a paso en **Autodesk CFD** (y comparativa Fluent) y validación de potencia/cizallamiento.
- [18_Trazabilidad_Scripts_Tomo1.md](18_Trazabilidad_Scripts_Tomo1.md) — **Trazabilidad interna (`48 equipos`):** enlace entre `diseno_equipos.py`, `ver_calculos_tfg.py`, `tfg.db` (composiciones másicas/molares + interfaz ChemCAD), `Fatima.dwg` (`MPRE`) y el Tomo I entregable (incluye nota de geometría futura de depósitos: cónicos, balas y cilíndricos).
- [17_Parametros_Ecuaciones_Simulacion_Literatura.md](17_Parametros_Ecuaciones_Simulacion_Literatura.md) — **Manual auditable de simulación (Python + ChemCAD):** paquete NRTL/SRK, reacciones y conversiones exactas (`Humbird 2011`, `Jafari-Gohargan 2026`), especificaciones de las 6 columnas, modelos cinéticos (`Saeman`, `Chrastil`/`Cuevas 2021`, `Kadam 2004`, `Veloso 2026`), diseño de agitación sin cizalla, digestor UASB + **ADM1 (26 estados)** y referencias clicables.
- [16_Futuras_Mejoras_y_Feedback_Docente.md](16_Futuras_Mejoras_y_Feedback_Docente.md) — **Feedback docente OGP, estrategia ChemCAD/Python y propiedades NREL:** comentarios oficiales de Mercado, Localización (10/10) e Implantación (8,75/10), inventario de componentes ChemCAD y tablas exactas de propiedades de `Wooley & Putsche (1996)` y `Humbird (2011)`.
- [15_Proceso_Paso_a_Paso_Equipos_Corrientes_y_Ecuaciones.md](15_Proceso_Paso_a_Paso_Equipos_Corrientes_y_Ecuaciones.md) — **Guía verificada equipo a equipo (`MPRE` / `D_bloques`):** recorrido completo de las 6 etapas, inventario maestro de las 64 corrientes `C-01A..C-49`, reacciones estequiométricas y ecuaciones de diseño (`diseno_equipos.py`).
- [14_Estructura_Maestra_5_Tomos_TFG.md](14_Estructura_Maestra_5_Tomos_TFG.md) — **Mapa oficial de los 5 Tomos del TFG (modelo UGR `TFG\Fatima`):** Tomo I (`1..7` y `5.1..5.10`), Tomo II (Planos), Tomo III (Pliego), Tomo IV (Presupuestos) y Tomo V (ESS + EIA) conectados a cada ficha y herramienta.
- [11_Datos_Maestros_Mercado_Localizacion_Implantacion.md](11_Datos_Maestros_Mercado_Localizacion_Implantacion.md) — **Todo en uno:** composiciones (doble base Aspen/bruta), campañas `6.936 h/año`, caudales punta $Q_{\text{máx}}$, precios/ingresos, matrices de macrolocalización y Brown-Gibson (Loja), suministros, 17 empleados y tabla completa de las 13 actividades SLP.
- [12_Lista_Maestra_Corrientes_y_Componentes.md](12_Lista_Maestra_Corrientes_y_Componentes.md) — **Corrientes `01..46`:** origen $\to$ destino, fase, $T/P$, componentes químicos exactos que transporta cada corriente y propiedades fisicoquímicas/ATEX/materiales clave.
- [13_Formulario_Ecuaciones_de_Diseno.md](13_Formulario_Ecuaciones_de_Diseno.md) — **Formulario de ingeniería:** reactores (CSTR/N-CSTR/PFR/Chrastil/RSM/UASB), separación (Rachford-Rice, $\Sigma$, Fenske-Underwood, adsorción), transferencia de calor/secado, hidráulica/bombas (`Programacion`), ASME VIII y economía OGP/Turton.

## Sistema y Gobernanza de la Wiki
- [SCHEMA.md](SCHEMA.md) — Reglas de las 3 capas (`raw` / `wiki` / entregables), convenciones YAML y protocolos `INGEST`, `QUERY` y `LINT`.
- [00_INDICE_SEGUNDO_CEREBRO.md](00_INDICE_SEGUNDO_CEREBRO.md) — Portada ejecutiva con las cifras maestras invariables del TFG y mapa de `.md` históricos.
- [log.md](log.md) — Registro cronológico *append-only* de ingestas, auditorías y hitos.
- [06_Hoja_Ruta_y_Pendientes.md](06_Hoja_Ruta_y_Pendientes.md) — Semáforo global de entregables del TFG y checklist detallado de `MPRE` $\to$ PFD $\to$ P&ID.
- [07_PUNTO_DE_CONTROL.md](07_PUNTO_DE_CONTROL.md) — Estado exacto verificado del último cierre de trabajo para retomar sin pérdida de contexto.

## Bloque 1 — Estudios Previos (Cerrados y Auditados)
- [01_Mercado_y_Capacidad.md](01_Mercado_y_Capacidad.md) — Disponibilidad regional (Córdoba–Granada–Jaén), modelos Jackson-Black / Massey-Black, escenario `B-5*` ($120.000\text{ t b.s./año}$), campañas estacionales, caudales punta $Q_{\text{máx}}$ e ingresos ($28,13\text{ M€/año}$).
- [02_Localizacion_y_Parcela_Loja.md](02_Localizacion_y_Parcela_Loja.md) — Selección de Loja (P.I. San Isidro, `0032503VG0103C0000QR`, $24.637,2\text{ m}^2$), PGOU, 13 actividades SLP ($24.500\text{ m}^2$), accesos y pasos de cebra.

## Bloque 2 — Ingeniería de Proceso, CAD y Cálculo
- [03_Ingenieria_Proceso_y_Balances.md](03_Ingenieria_Proceso_y_Balances.md) — Criterio de doble base química, secuencia tecnológica validada, cinéticas (Chrastil/RSM), 6 columnas y lazos `ISA-5.1`.
- [04_Planos_AutoCAD_y_Modificaciones.md](04_Planos_AutoCAD_y_Modificaciones.md) — Mapa de pestañas CAD (`D_bloques`, `MPRE`, `Flujo`, `P&D`, `Actividades`, `Espacios`, `auxiliares`) y trazabilidad de `ACC-01..ACC-09`.
- [09_Motor_Calculo_Python_y_Bases_Datos.md](09_Motor_Calculo_Python_y_Bases_Datos.md) — Suite propia en Python (`F:\universidad\TFG\Programacion`): solver de tuberías (Brent, vapor 1D/2D, gas compresible), digitalización de bombas y bases SQLite (`tfg.db`, `vapor.db`, `tuberias.db`, `bombas.db`).
- [10_Ingesta_Seminario2_y_Reactores.md](10_Ingesta_Seminario2_y_Reactores.md) — Ingesta de `Seminario2.tex` (decisiones de diseño, 6 mejoras pendientes para PFD, balances flash/centrífuga) y apuntes de dimensionamiento de reactores CSTR en serie / PFR (`transcripcion_0/1.txt`).

## Bloque 3 — Bibliografía, Gemelo Digital y Recursos Externos
- [05_SCADA_3D_y_Bibliografia.md](05_SCADA_3D_y_Bibliografia.md) — Guía del visor SCADA 3D (`SCADA_Biorrefineria`), normativa (`ISO 10628`, `ISA-5.1`, `APQ`, `EN 15376`, `RED III`) y artículos base.
- [08_Biblioteca_y_Fuentes_Externas.md](08_Biblioteca_y_Fuentes_Externas.md) — Catálogo curado de los 62 libros, artículos y transcripciones en `F:\universidad\Mi_TFG` y `F:\universidad\libros_auxiliares_para_tfg`, mapeados por uso directo en el TFG.
