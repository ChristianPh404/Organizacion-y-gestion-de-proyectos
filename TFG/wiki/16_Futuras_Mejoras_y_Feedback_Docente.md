---
tipo: hoja_ruta
area: gestion
estado: activo
actualizado: 2026-12-10
---

# 16. Futuras Mejoras, Skills Pendientes y Feedback Docente Oficial

> **Propósito:** Registrar en el Segundo Cerebro las mejoras futuras identificadas, el *feedback* oficial obtenido en las entregas de Organización y Gestión de Proyectos (OGP) y las herramientas/skills opcionales a evaluar en la fase final del TFG.

---

## 1. Feedback Oficial Docente de las Entregas OGP (Acciones para el TFG Definitivo)

### A. Estudio de Mercado y Capacidad
- **Comentario docente:** *«Muy completo. Buen trabajo. No es necesario llegar a tanto detalle en algunos apartados como Planificación Mensual de Operación. Incluir más detalles sobre las empresas competidoras.»*
- **Acciones aplicadas / pendientes:**
  - [x] Mantener el Capítulo 3 del Tomo I con el nivel de síntesis adecuado para un análisis de mercado, y **trasladar el criterio operativo de las 3 campañas estacionales y modularidad ($2 \times 55\%$ / trenes paralelos)** al **Apartado 5.4.1** (`capitulo5_estudio_tecnico.tex`), donde justifica directamente el sobredimensionamiento, el *turndown*, la limpieza CIP en línea y la continuidad operativa ante fallo.
  - [x] Incorporar en el Capítulo 3 (`capitulo3_tamano.tex`) un desglose específico de las **empresas competidoras** en bioetanol a nivel nacional y en biomasa oleícola a nivel andaluz (MIEA / SABI).
  - [ ] Al redactar el Tomo IV (Evaluación Económica), contrastar márgenes operativos frente a los principales operadores nacionales de bioetanol y plantas de biomasa de Andalucía.

### B. Estudio de Localización (**Nota: 10,0 / 10**)
- **Comentario docente:** *«Bien justificadas las decisiones sobre cada factor. En el plano de emplazamiento marcar de forma más clara la delimitación de la parcela. Podría incluirse un segundo plano de situación a mayor escala para dar más detalle sobre el entorno del nuevo proyecto.»*
- **Acciones aplicadas / pendientes:**
  - [x] Conservar en el Capítulo 4 (`capitulo4_localizacion.tex`) la justificación detallada factor por factor de Granada (`8,97`), Córdoba (`8,42`) y Jaén (`7,48`).
  - [ ] **Tomo II (Planos — Emplazamiento):** Reforzar el grosor y contraste cromático del contorno catastral de la parcela (`0032503VG0103C0000QR`) en el Plano de Emplazamiento (`1:2.000`).
  - [ ] **Tomo II (Planos — Situación):** Añadir un **segundo plano de situación a mayor escala** (p. ej. `1:10.000` o `1:25.000` complementando al `1:100.000`) para mostrar con mayor detalle el entorno inmediato de Loja, enlaces a la A-92 y el P.I. San Isidro.

### C. Estudio de Implantación (**Nota: 8,75 / 10**)
- **Acciones aplicadas / pendientes:**
  - [x] Separar **Sala de Control Central (Área 10, `400 m²`)** y **Laboratorio de Control de Calidad e I+D (Área 11, `700 m²`)** en el Apartado 5.5 del Tomo I (14 actividades SLP, matriz $14\times 14$ y nuevo diagrama triangular).
  - [ ] **Tomo II (Planos — Implantación):** Actualizar los planos CAD de Interrelación de Actividades, Interrelación de Espacios e Implantación General para reflejar las 14 actividades separadas.
  - [ ] **Tomo I (Apartado 5.2):** Exportar la pestaña `D_bloques` de `Fatima.dwg` a `TOMO1/figuras/D_bloques.pdf` para que se inserte automáticamente.

---

## 2. Futuras Implementaciones de Agente / Skills (Fase Final y Defensa)

### Repositorio evaluado: `ShaishavMaisuria/research-paper-lifecycle-skills`
- **Decisión:** **No instalar el paquete completo (~42 skills)** dentro del repositorio del TFG para evitar solapamiento con el plugin oficial de *Scientific Literature* (`citation-checker`, `literature-search-openalex`, `paper-finder`) y evitar ruido en el repositorio y en GitHub Pages.
- **Skills puntuales a valorar solo en la recta final del TFG (instalación selectiva o global):**
  1. **Defensa oral y Q&A crítico (*presentation / hostile Q&A rehearsal*):** para preparar `Presentación_TFG.pptx`, notas cronometradas y simulacro de preguntas difíciles del tribunal de la UGR.
  2. **Revisión crítica final (*reviewer simulation / preflight check*):** para una auditoría final de redacción, coherencia y argumentación técnica de los 5 tomos antes del depósito.

---

## 3. Pendientes de Portada y Edición Final
- [ ] Sustituir `[Nombre del Tutor]` por el nombre definitivo del tutor/a en la portada de `TOMO1/tomo1_memoria.tex` y `TOMO1/capitulo7_balances.tex`.
