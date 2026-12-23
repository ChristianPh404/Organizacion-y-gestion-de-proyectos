# Segundo Cerebro (Wiki Técnica) — TFG Biorrefinería Oleícola

**Proyecto:** *Biorrefinería Oleícola por Vía Enzimática y Organosolv ($120.000\text{ t b.s./año}$)*  
**Emplazamiento:** *P.I. San Isidro, Loja (Granada) — Parcela `0032503VG0103C0000QR` ($24.637,2\text{ m}^2$)*  
**Autor:** *Christian Pérez Hita — Grado en Ingeniería Química, Universidad de Granada (UGR)*

---

## Navegación Rápida por Bloques de Conocimiento

> **Sistema Karpathy LLM Wiki:** Consulta [SCHEMA.md](SCHEMA.md) (reglas de mantenimiento), [index.md](index.md) (catálogo rápido por categoría) y [log.md](log.md) (historial cronológico).

| Nº | Página de la Wiki | Qué encontrarás aquí |
| :---: | :--- | :--- |
| **20** | [**TODO / Revisiones y Guía de Aprovechamiento (5 Tomos)**](20_TODO_Revisiones_y_Guia_5_Tomos.md) | **Lista maestra de `TODO`/revisiones del TFG** (CAD, SCADA, pre-entrega) + qué extraer de `Proyecto biomasa/` y `BAT Villarino` para los Tomos I–V, normativa andaluza actualizada y referencias reales de EsIA. |
| **19** | [**Simulación CFD del Biorreactor PSSF (`BF-02`)**](19_Simulacion_CFD_Biorreactor_PSSF.md) | **Guía práctica Autodesk CFD / ANSYS Fluent:** datos geométricos de `BF-02` ($9+1\times 436{,}2\text{ m}^3$), reología *Herschel-Bulkley*, límites de viscosidad, mallado de región rotativa y métricas de mezcla/cizallamiento. |
| **18** | [**Trazabilidad Interna: Scripts Python, `tfg.db`, CAD (`MPRE`) y Tomo I**](18_Trazabilidad_Scripts_Tomo1.md) | **Mapa maestro de trazabilidad (`48 equipos`):** enlace exacto entre `diseno_equipos.py`, `ver_calculos_tfg.py`, `tfg.db` (composiciones másicas/molares y ChemCAD), `TFG.dwg` (`MPRE`) y las secciones/anexos del Tomo I entregable. |
| **17** | [**Parámetros, Ecuaciones y Modelos de Simulación (Literatura)**](17_Parametros_Ecuaciones_Simulacion_Literatura.md) | **Manual auditable de simulación (Python + ChemCAD):** NRTL/SRK, reacciones y conversiones exactas (`Humbird 2011`, `Jafari-Gohargan 2026`), las 6 columnas, cinéticas (`Saeman`, `Chrastil`/`Cuevas 2021`, `Kadam 2004`, `Veloso 2026`), diseño de agitación sin cizalla, digestor UASB + **ADM1 (26 estados)** y referencias clicables. |
| **16** | [**Futuras Mejoras, Estrategia ChemCAD/Python y Feedback Docente**](16_Futuras_Mejoras_y_Feedback_Docente.md) | **Hoja de evolución y propiedades NREL:** comentarios oficiales de Mercado, Localización (10/10) e Implantación (8,75/10), arquitectura híbrida **Python + ChemCAD**, inventario de componentes y tablas exactas de propiedades extraídas de `Wooley & Putsche (1996)` y `Humbird (2011)`. |
| **15** | [**Proceso Paso a Paso: Equipos, Corrientes (`C-XX`), Reacciones y Ecuaciones**](15_Proceso_Paso_a_Paso_Equipos_Corrientes_y_Ecuaciones.md) | **Guía técnica integral verificada:** recorrido equipo a equipo (`CT-01` a `Q-01`), inventario completo de las 64 corrientes `C-01A..C-49`, reacciones químicas, cinéticas y ecuaciones de dimensionamiento enlazadas con `MPRE`, `D_bloques` y `diseno_equipos.py`. |
| **14** | [**Estructura Maestra de los 5 Tomos del TFG**](14_Estructura_Maestra_5_Tomos_TFG.md) | **Mapa completo de entrega (modelo `TFG\Fatima`):** Tomo I (`1..7`, `5.1..5.10`), Tomo II (Planos), Tomo III (Pliego), Tomo IV (Presupuestos) y Tomo V (Seguridad y Salud + EIA). |
| **11** | [**Datos Maestros: Mercado, Localización e Implantación**](11_Datos_Maestros_Mercado_Localizacion_Implantacion.md) | **Consulta rápida unificada:** composiciones (doble base), campañas `6.936 h/año`, $Q_{\text{máx}}$, precios, matrices Granada/Loja (Brown-Gibson), parcela/servicios, 17 trabajadores y las 13 áreas SLP. |
| **12** | [**Lista Maestra de Corrientes (`01..46`) y Componentes**](12_Lista_Maestra_Corrientes_y_Componentes.md) | **Qué lleva cada corriente:** tabla completa `01..46` (origen $\to$ destino, fase, $T/P$, composición exacta) + propiedades fisicoquímicas, ATEX y materiales recomendados. |
| **13** | [**Formulario Maestro de Ecuaciones de Diseño**](13_Formulario_Ecuaciones_de_Diseno.md) | **Ecuaciones de cálculo del TFG:** reactores (CSTR/PFR/Chrastil/RSM/UASB), flash/centrífugas/destilación/adsorción, calor/secado, hidráulica (`Programacion`), ASME VIII y economía Turton/OGP. |
| **01** | [**Mercado, Estacionalidad y Capacidad**](01_Mercado_y_Capacidad.md) | Disponibilidad en Córdoba–Granada–Jaén, modelos Jackson-Black y Massey-Black, escenario `B-5*` ($120.000\text{ t b.s./año}$), campañas de $6.936\text{ h/año}$ ($289\text{ d}$), caudales punta $Q_{\text{máx}}$ e ingresos ($28,13\text{ M€/año}$). |
| **02** | [**Localización (Loja) e Implantación (SLP)**](02_Localizacion_y_Parcela_Loja.md) | Parámetros urbanísticos PGOU Loja, desglose exacto de las **13 actividades SLP** ($24.500\text{ m}^2$), accesos segregados, ubicación accesible del Laboratorio y pasos de cebra. |
| **03** | [**Ingeniería de Proceso, Cinética y Control**](03_Ingenieria_Proceso_y_Balances.md) | Frontera de cálculo (base bruta vs estructural Aspen), secuencia química validada etapa por etapa, ecuaciones cinéticas (Chrastil/RSM), 6 columnas y lazos `ISA-5.1`. |
| **04** | [**Planos CAD y Modificaciones (`ACC-01..09`)**](04_Planos_AutoCAD_y_Modificaciones.md) | Mapa de todas tus pestañas CAD (`D_bloques`, `MPRE`, `Flujo`, `P&D`, `Actividades`, `Espacios`, `auxiliares`) y tabla comparativa de las 9 modificaciones introducidas en `MPRE` vs `D_bloques`. |
| **05** | [**SCADA 3D / HMI, Normas y Bibliografía**](05_SCADA_3D_y_Bibliografia.md) | Guía de uso del gemelo digital 3D (`SCADA_Biorrefineria`), normas `ISO 10628` / `ISA-5.1` / `APQ` / `EN 15376` y artículos científicos clave. |
| **06** | [**Hoja de Ruta, Estado y Pendientes**](06_Hoja_Ruta_y_Pendientes.md) | Semáforo de entregables cerrados vs pendientes y **checklist paso a paso** para construir el PFD y el P&ID definitivos a partir de `MPRE`. |
| **07** | [**Punto de Control Actual**](07_PUNTO_DE_CONTROL.md) | Estado verificado del último cierre de trabajo para retomar al instante. |
| **08** | [**Biblioteca y Fuentes Externas (`Mi_TFG` + Libros)**](08_Biblioteca_y_Fuentes_Externas.md) | Catálogo curado de los 62 libros, artículos y transcripciones en `F:\universidad\Mi_TFG` y `F:\universidad\libros_auxiliares_para_tfg` (Turton, Seborg, Storch, Liu, Wyman, Al-Malah). |
| **09** | [**Motor de Cálculo Python y Bases SQLite**](09_Motor_Calculo_Python_y_Bases_Datos.md) | Documentación de `F:\universidad\TFG\Programacion` (solver Brent de tuberías, vapor 1D/2D, gas compresible, digitalización de bombas y `tfg.db`). |
| **10** | [**Ingesta: Seminario 2 y Reactores**](10_Ingesta_Seminario2_y_Reactores.md) | Decisiones de diseño con tutor, 6 mejoras obligatorias para el PFD (`Flujo`) y metodología CSTR en serie / PFR de `Mi_TFG\Doc\`. |

---

## Resumen Ejecutivo de Cifras Invariables del Proyecto ("Single Source of Truth")

- **Alimentación anual (`B-5*` sin orujo):** $120.000\text{ t b.s./año}$ = $15.000\text{ t}$ hueso (`B-1`, 8 % hum.) + $40.000\text{ t}$ hoja (`B-2`, 40 % hum.) + $65.000\text{ t}$ madera de poda (`B-4`, 20 % hum.).
- **Caudal nominal seco a reactores:** $17,30\text{ t b.s./h}$ ($17.301\text{ kg b.s./h}$) constantes durante $6.936\text{ h/año}$ ($289\text{ días}$: $867\text{ h}$ hueso + $2.312\text{ h}$ hoja + $3.757\text{ h}$ madera).
- **Producciones anuales:**
  - Bioetanol 2G anhidro ($>99,5\%\text{ p/p}$): **$15.672\text{ t/año}$** ($Q_{\text{máx}} = 2.523\text{ kg/h}$ en campaña madera).
  - Lignina técnica pura ($90\%$): **$9.847\text{ t/año}$** ($Q_{\text{máx}} = 2.414\text{ kg/h}$ en campaña hueso).
  - Fracción sólida rica en lignina: **$87.747\text{ t/año}$** ($Q_{\text{máx}} = 15.278\text{ kg/h}$).
  - $\text{CO}_2$ biogénico ($>98\%$): **$51.213\text{ t/año}$** ($Q_{\text{máx}} = 8.849\text{ kg/h}$).
  - Biogás depurado: **$35.150.068\text{ m}^3\text{/año}$** ($Q_{\text{máx}} = 5.241,9\text{ m}^3\text{/h}$).
  - Biofertilizante sólido: **$5.173\text{ t/año}$**.
- **Parcela e Implantación:** $24.637,2\text{ m}^2$ reales en Loja (`0032503VG0103C0000QR`) $\rightarrow$ $24.500,0\text{ m}^2$ asignados en **13 actividades SLP** ($+137,2\text{ m}^2$ reserva), ocupación edificada $56,0\%$ ($13.800\text{ m}^2 < 70\%\text{ PGOU}$), $85\text{ plazas}$ aparcamiento.

---

## Índice de Todos los Archivos Markdown Históricos del Proyecto

Además de las 6 páginas sintetizadas de esta Wiki, puedes consultar directamente los documentos `.md` específicos de auditoría y contexto repartidos en el repositorio:
1. [Base_Conocimiento_Proceso_PID.md](../Base_Conocimiento_Proceso_PID.md) — Normas ISO/ISA y cinética base.
2. [Memoria_ingenieria_y_mercado.md](../Memoria_ingenieria_y_mercado.md) — Modelos Chrastil/RSM, balance 1.000 kg Romero-García y tabla de las 6 columnas.
3. [contexto_proyecto.md](../contexto_proyecto.md) — Precios unitarios, escenarios B-1..B-5 y arquitectura inicial de corrientes.
4. [Implantacion/contexto_apartado_1_3_equipos.md](../Implantacion/contexto_apartado_1_3_equipos.md) — Tabla puente entre modificaciones de equipos e impacto en layout.
5. [Estudio_de_Mercado/Auditoria_Datos_y_Fuentes.md](../Estudio_de_Mercado/Auditoria_Datos_y_Fuentes.md) — Trazabilidad capítulo a capítulo del Estudio de Mercado.
6. [Estudio_de_Mercado/informe_auditoria_capitulos_7_8_9.md](../Estudio_de_Mercado/informe_auditoria_capitulos_7_8_9.md) — Verificación matemática independiente de balances y caudales envolventes.
7. [Estudio_de_Mercado/registro_cambios.md](../Estudio_de_Mercado/registro_cambios.md) — Historial editorial y depuración bibliográfica BibTeX.
8. [Diagramas/resumen_grafo_proceso.md](../Diagramas/resumen_grafo_proceso.md) y [Diagramas/reporte_grafo_proceso.md](../Diagramas/reporte_grafo_proceso.md) — Grafo extraído de prueba P&ID (`04-PFD-201`).
9. [SCADA_Biorrefineria/README.md](../SCADA_Biorrefineria/README.md) e [INSTRUCCIONES_AUTOCAD_3D.md](../SCADA_Biorrefineria/INSTRUCCIONES_AUTOCAD_3D.md) — Documentación del visor SCADA 3D.
