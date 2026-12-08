# Registro Cronológico de la Wiki (`log.md`)

> Formato parseable: `## [YYYY-MM-DD] <operacion> | <título>` (`ingest`, `query`, `lint`, `milestone`). Solo añadir entradas al final (*append-only*).

## [2026-11-24] milestone | Creación inicial del Segundo Cerebro (00..07)
- Creadas las 7 páginas base de la wiki sintetizando Estudio de Mercado (`estudio_mercado2.pdf`), Localización (`estudio_localizacion.pdf`), Implantación SLP (`estudio_implantacion.pdf`), `Base_Conocimiento_Proceso_PID.md`, `Memoria_ingenieria_y_mercado.md`, `contexto_proyecto.md`, `Plan_Modificaciones_AutoCAD_TFG.xlsx` y `SCADA_Biorrefineria`.
- Aplicadas las 9 acciones técnicas (`ACC-01..ACC-09`) en las pestañas `MPRE` y `D_bloques` de `Fatima.dwg`.

## [2026-11-25] milestone | Cierre de Estudio de Implantación y pulido de MPRE/D_bloques
- Corregido el conflicto `biblatex` vs `thebibliography` en `estudio_implantacion.tex`; compilado limpio a 13 páginas con diagrama triangular cerrado y DNI actualizado.
- Añadida columna `46` (`Agua: x`) a la tabla de corrientes de `MPRE` y reubicado el rótulo de agua desmineralizada dentro del margen de impresión de `D_bloques`.

## [2026-11-29] ingest | Adopción del patrón Karpathy LLM Wiki e inventario de fuentes externas
- Incorporada arquitectura de 3 capas mediante `SCHEMA.md`, `index.md` y `log.md`.
- Escaneadas y catalogadas tres carpetas externas de fuentes crudas (`raw`): `F:\universidad\Mi_TFG` (42 archivos), `F:\universidad\TFG\Programacion` (23 archivos) y `F:\universidad\libros_auxiliares_para_tfg` (20 archivos), creando `08_Biblioteca_y_Fuentes_Externas.md` y `09_Motor_Calculo_Python_y_Bases_Datos.md`.
- **Lint inicial detectado:**
  1. **Discrepancia de horas operativas anuales:** `estudio_mercado2.tex` y `01_Mercado_y_Capacidad.md` emplean $8.000\text{ h/año}$ ($15,00\text{ t b.s./h}$), mientras que `estudio_implantacion.tex` menciona $6.936\text{ h/año}$ ($17,30\text{ t b.s./h}$). Pendiente armonizar en la memoria final del TFG.
  2. **Duplicado de plano CAD:** existe una copia antigua de `Fatima.dwg` en `F:\universidad\Mi_TFG\plano\Fatima.dwg`; documentada alerta para usar siempre `4º\proyectos\Organizacion y gestion de proyectos\Planos_DWG\Fatima.dwg`.
  3. **Tooling revisado:** `Graphify` no está instalado aún (recomendado instalar vía `uv tool install graphifyy` / `pipx`); `Hermes Agent` evaluado como opcional para automatización 24/7 en Obsidian.

## [2026-11-29] ingest | Ingesta de Seminario2 y transcripciones + instalación de Graphify
- Creada [10_Ingesta_Seminario2_y_Reactores.md](10_Ingesta_Seminario2_y_Reactores.md) extrayendo decisiones de diseño de `Seminario2.tex` (6 mejoras para el PFD `Flujo`, balance flash/centrífuga) y metodología CSTR en serie / PFR de `transcripcion_0.txt` y `transcripcion_1.txt`.
- Instalado `graphifyy==0.9.123` con `uv` (Python 3.12) y registrada la skill nativa `antigravity-windows` en `C:\Users\chris\.gemini\config\skills\graphify\SKILL.md`.
- Generados grafos de conocimiento en `F:\universidad\TFG\Programacion\graphify-out\` (`171` nodos, `321` aristas) y `TFG\wiki\graphify-out\` (`90` nodos, `113` aristas), fusionados en el grafo interactivo unificado `TFG\wiki\graphify-out\graph.html` (**261 nodos y 434 aristas**, navegable directamente en el navegador sin Obsidian).

## [2026-11-29] lint | Armonización global a 6.936 h/año (289 días, 17,30 t b.s./h)
- Unificado el horizonte operativo en todo el TFG (`estudio_mercado2.tex`, `estudio_localizacion.tex`, `estudio_implantacion.tex` y `TFG/wiki/`) a **$6.936\text{ h/año}$** ($289\text{ días hábiles}$ en tres turnos, incluyendo vacaciones obligatorias de agosto, festivos y paradas técnicas) con caudal seco constante de **$17,30\text{ t b.s./h}$** ($17.301\text{ kg b.s./h}$).
- Recalculadas exactamente las duraciones de campaña (`867 h` hueso + `2.312 h` hoja + `3.757 h` madera = `6.936 h` exactas), la Tabla 2.6, la Figura 2.1, la Tabla 7.3 de envolventes $Q_{\text{máx}}$, la Figura 7.1 y los Capítulos 8 y 9 de `estudio_mercado2.tex`.
- Recompilado `estudio_mercado2.pdf` y regenerado el grafo unificado `TFG\wiki\graphify-out\graph.html`.

## [2026-11-29] synthesis | Creación de 3 Fichas Maestras de Referencia Rápida (11, 12 y 13)
- Creada `11_Datos_Maestros_Mercado_Localizacion_Implantacion.md` consolidando todas las tablas, composiciones (doble base), caudales punta ($6.936\text{ h/año}$), matrices de macrolocalización/Brown-Gibson, infraestructuras de Loja, plantilla (17 empleados) y 13 actividades SLP.
- Creada `12_Lista_Maestra_Corrientes_y_Componentes.md` detallando los componentes exactos, fases, condiciones y propiedades ATEX/materiales de las corrientes `01..46`.
- Creada `13_Formulario_Ecuaciones_de_Diseno.md` reuniendo las ecuaciones de reactores, separación, transferencia de calor/secado, hidráulica (enlazada a `F:\universidad\TFG\Programacion`), recipientes ASME VIII y economía OGP/Turton.
- Actualizados `index.md` y `00_INDICE_SEGUNDO_CEREBRO.md` colocando las 3 fichas maestras en cabecera de navegación.

## [2026-11-29] architecture | Mapa Maestro de los 5 Tomos y Reestructuración del Grafo Graphify
- Creada `14_Estructura_Maestra_5_Tomos_TFG.md` replicando la estructura oficial UGR de `F:\universidad\TFG\Fatima` (Tomo I Memoria y Anexos `1..7` / `5.1..5.10`, Tomo II Planos, Tomo III Pliego, Tomo IV Presupuestos, Tomo V ESS + EIA).
- Reestructurado el grafo Graphify de la Wiki (`TFG\wiki\graphify-out\graph.html` y `GRAPH_REPORT.md`) para que los nodos centrales (God Nodes) sean los 5 Tomos y los Hubs temáticos (`Corrientes`, `Diseño y Ecuaciones`, `Parámetros Iniciales`, `Tuberías y Bombas`), integrando el motor Python de forma limpia sin eclipsar la ingeniería del TFG.
