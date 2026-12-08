---
tipo: schema
proyecto: TFG-Biorrefineria-Oleicola
actualizado: 2026-11-29
patron: Karpathy LLM Wiki
---

# SCHEMA — Manual de Operaciones del Segundo Cerebro (LLM Wiki)

Este archivo define las reglas de arquitectura, mantenimiento y calidad que **cualquier agente LLM** (Antigravity, Claude Code, Codex o Hermes Agent) debe seguir al trabajar sobre esta base de conocimiento. Está basado en el patrón **LLM Wiki** de Andrej Karpathy.

---

## 1. Arquitectura en Tres Capas

### Capa 1 — Fuentes Crudas Inmutables (`raw`)
El agente **lee** estas fuentes para extraer conocimiento, pero **NUNCA las modifica ni las borra**:
1. `F:\universidad\4º\proyectos\Organizacion y gestion de proyectos\TFG\Articulos\` — Artículos científicos base del estudio de mercado y proceso.
2. `F:\universidad\4º\proyectos\Organizacion y gestion de proyectos\TFG\Estudio_de_Mercado\Datos_y_Fuentes_Oficiales\` — AICA, MAPA, MITECO, CORES, DOUE, SABI, MIEA.
3. `F:\universidad\Mi_TFG\` — Libros de bioetanol, bioprocesos (Shijie Liu), control, GEKKO, `Seminario2`, transcripciones de tutorías y `library.bib`. *(Nota crítica: `Mi_TFG\plano\Fatima.dwg` es una copia antigua; el plano maestro activo está en `4º\proyectos\Organizacion y gestion de proyectos\Planos_DWG\Fatima.dwg`.)*
4. `F:\universidad\libros_auxiliares_para_tfg\` — Manuales de referencia (Turton, Seborg, Storch de Gracia, Al-Malah Aspen Plus, Himmelblau, Rice & Do, SCADA Security, Six Sigma).
5. `F:\universidad\TFG\Programacion\` — Código fuente Python y bases de datos SQLite del motor de cálculo hidráulico, vapor y bombas.

### Capa 2 — La Wiki Compilada (`TFG/wiki/`)
El agente es el **propietario del mantenimiento** de esta carpeta. Aquí el conocimiento no se re-descubre en cada pregunta (como en un RAG tradicional), sino que se **compila, interconecta y mantiene coherente** de forma incremental.
- Compatible 100 % con **Obsidian** (Graph View + plugin Dataview gracias al frontmatter YAML) y con navegación directa por agentes.
- **Archivos especiales obligatorios:**
  - `SCHEMA.md` (este archivo): reglas y flujos de trabajo.
  - `index.md`: catálogo orientado a contenido (una línea por página, agrupado por categoría). El agente lo lee primero ante cualquier consulta.
  - `log.md`: registro cronológico *append-only* de ingestas, consultas archivadas y pasadas de *lint*.

### Capa 3 — Entregables Oficiales del TFG (Salida)
Memorias LaTeX (`estudio_mercado2.tex`, `estudio_localizacion.tex`, `estudio_implantacion.tex`), planos CAD (`Planos_DWG\Fatima.dwg`) y SCADA 3D (`SCADA_Biorrefineria\`).
- **Regla de oro editorial:** Las memorias LaTeX **nunca** mencionan nombres de archivos locales internos (como `Fatima.dwg` o nombres de pestañas CAD) ni referencias a esta wiki.

---

## 2. Convenciones de Formato de Páginas

Toda página nueva creada en `TFG/wiki/` debe incluir:
1. **Frontmatter YAML** (para Obsidian Dataview y filtrado rápido):
   ```yaml
   ---
   tipo: concepto | entidad | fuente | sintesis | calculo | control
   area: mercado | localizacion | implantacion | proceso | cad | economia | seguridad
   estado: borrador | activo | cerrado
   actualizado: YYYY-MM-DD
   fuentes: ["Referencia 1", "Referencia 2"]
   ---
   ```
2. **Enlaces relativos claros** entre páginas de la wiki (`[Texto](archivo.md)`) para evitar páginas huérfanas y construir grafo denso en Obsidian / Graphify.
3. **Cifras verificables con unidades** (SI preferente, coma decimal en español) coherentes con el *"Single Source of Truth"* de [00_INDICE_SEGUNDO_CEREBRO.md](00_INDICE_SEGUNDO_CEREBRO.md). Si una nueva fuente contradice un dato previo, **marcar explícitamente la contradicción** con un bloque `> [!WARNING] Discrepancia detectada` en lugar de sobrescribir en silencio.

---

## 3. Operaciones Estándar del Agente

### A. `INGEST` (Ingerir nueva fuente)
Cuando el usuario aporte un nuevo artículo, capítulo de libro, cálculo de ChemCAD/Aspen o transcripción:
1. Leer la fuente desde su carpeta `raw` sin modificarla.
2. Extraer datos cuantitativos, ecuaciones, criterios normativos o decisiones de diseño.
3. Crear o actualizar la(s) página(s) afectadas en `TFG/wiki/` y sus enlaces cruzados.
4. Actualizar `index.md` y añadir una entrada al final de `log.md` con prefijo `## [YYYY-MM-DD] ingest | Título`.

### B. `QUERY` (Consultar y capitalizar respuestas)
1. Leer `index.md` primero para localizar las páginas relevantes (evitar escanear todo el disco a ciegas).
2. Responder citando las páginas de la wiki y las fuentes primarias.
3. **Capitalización:** Si la consulta genera una tabla comparativa, cálculo nuevo o análisis valioso (p. ej., dimensionamiento de un reactor o estimación CAPEX con Turton), proponer o archivar directamente el resultado como nueva página en `TFG/wiki/` y registrarlo en `log.md` (`## [YYYY-MM-DD] query | Título`).

### C. `LINT` (Auditoría periódica de salud de la wiki)
Cuando el usuario pida revisar la salud del Segundo Cerebro (o al cerrar cada hito del TFG):
1. Detectar **contradicciones numéricas** entre páginas (comprobación de horizonte operativo único de `6.936 h/año` y caudal seco `17,30 t b.s./h`, balance de superficies `24.637,2 m²`, etc.).
2. Localizar **páginas huérfanas** sin enlaces entrantes o enlaces rotos.
3. Identificar **huecos de conocimiento** que ya están cubiertos por libros disponibles en [08_Biblioteca_y_Fuentes_Externas.md](08_Biblioteca_y_Fuentes_Externas.md) o scripts en [09_Motor_Calculo_Python_y_Bases_Datos.md](09_Motor_Calculo_Python_y_Bases_Datos.md).
4. Registrar el resultado en `log.md` (`## [YYYY-MM-DD] lint | Resumen`).
