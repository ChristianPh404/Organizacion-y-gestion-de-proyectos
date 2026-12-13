---
tipo: hoja_ruta
area: gestion
estado: activo
actualizado: 2026-12-12
---

# 16. Futuras Mejoras, Skills Pendientes y Feedback Docente Oficial

> **Propósito:** Registrar en el Segundo Cerebro las mejoras futuras identificadas, el *feedback* oficial obtenido en las entregas de Organización y Gestión de Proyectos (OGP) y las herramientas/skills opcionales a evaluar en la fase final del TFG.

---

## 1. Feedback Oficial Docente de las Entregas OGP (Acciones para el TFG Definitivo)

### A. Estudio de Mercado y Capacidad
- **Comentario docente:** *«Muy completo. Buen trabajo. No es necesario llegar a tanto detalle en algunos apartados como Planificación Mensual de Operación. Incluir más detalles sobre las empresas competidoras.»*
- **Acciones aplicadas / pendientes:**
  - [x] Mantener el Capítulo 3 del Tomo I con el nivel de síntesis adecuado para un análisis de mercado, y **trasladar el criterio operativo de las 3 campañas estacionales y modularidad (2 × 55 % / trenes paralelos)** al **Apartado 5.4.1** (`capitulo5_estudio_tecnico.tex`), donde justifica directamente el sobredimensionamiento, el *turndown*, la limpieza CIP en línea y la continuidad operativa ante fallo.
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
  - [x] Separar **Sala de Control Central (Área 10, `400 m²`)** y **Laboratorio de Control de Calidad e I+D (Área 11, `700 m²`)** en el Apartado 5.5 del Tomo I (14 actividades SLP, matriz 14 × 14 y nuevo diagrama triangular).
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
- [x] Integrado el contenido íntegro de Estudio de Mercado, Localización e Implantación en `TOMO1/tomo1_memoria.tex` (62 páginas compiladas sin errores) y corregido el diagrama relacional triangular de 14 actividades (`TOMO1/figuras/diagrama_triangular_14_actividades.pdf`).

---

## 4. Estrategia de Simulación y Balances de Materia y Energía (Apartado 5.3 / Anexo 7.1)

> **Duda técnica abierta (pendiente de decisión y validación con el tutor):** Cómo estructurar y con qué software ejecutar los balances rigurosos del Apartado 5.3 y el Anexo 7.1, combinando sólidos lignocelulósicos no convencionales (`glucano`, `galactano`, `xilano`, `lignina`, `extractivos`, `cenizas`), reacciones bioquímicas (PSSF y digestión anaerobia) y separaciones líquido-vapor rigurosas (destilación y absorción).

### Alternativas evaluadas

| Alternativa | Ventajas | Inconvenientes / Riesgos |
| :--- | :--- | :--- |
| **Opción A (Recomendada): Enfoque Híbrido Python + ChemCAD** | Aprovecha la experiencia previa en **ChemCAD** para las operaciones donde un simulador de procesos brilla (*Shortcut* + *Tower/SCDS* riguroso con **NRTL/UNIQUAC** en `Z-01`, `Z-02`, `V-101`, `SC-01`, `A-02` e intercambiadores) y usa **Python** donde los simuladores son rígidos (sólidos lignocelulósicos, cinética PSSF en `R-03`/`BF-01`/`BF-02`, digestor anaerobio `DA-01` y barrido automático de las 3 campañas `B-1`, `B-2`, `B-4`). | Requiere documentar claramente la interfaz entre bloques (transferencia de corrientes clarificadas desde Python a ChemCAD) y cerrar iterativamente el reciclo de disolvente (`Z-02` → `MX-01` → `R-02`). |
| **Opción B: Todo en ChemCAD (con *User Added Components*)** | Todo en un único entorno conocido. | Definir manualmente los sólidos lignocelulósicos (glucano, xilano, lignina, extractivos, cenizas) como *User Added Components* (propiedades $C_p$, $\rho$, $\Delta H_f^\circ$ de la base NREL Wooley & Putsche, 1996) y modelar reacciones biológicas PSSF / UASB es tedioso y propenso a errores de convergencia en reciclos. |
| **Opción C: Aspen Plus completo** | Estándar de la literatura (`Jafari-Gohargan2026`, NREL) con soporte nativo para sólidos (`SOLID`/`NC`), `NRTL-RK` y `RadFrac`. | Curva de aprendizaje elevada desde cero (nunca utilizado previamente), con riesgo de consumir demasiado tiempo en depurar convergencia de reciclos con sólidos. |
| **Opción D: Todo en Python** | Máximo control y automatización de las 3 campañas. | Poco práctico para diseñar con rigor torres de destilación multicomponente (`Z-01`, `Z-02`) y columnas de absorción presurizada (`A-02`, `SC-01`), donde conviene contrastar un método *shortcut* (Fenske-Underwood-Gilliland) seguido de un cálculo riguroso etapa a etapa. |

### Propuesta de segmentación práctica (Opción A — Híbrida)
1. **Bloque 1 — Python (Sólidos, Pretratamiento y Bioquímica):**
   - Acondicionamiento físico (`CL-01`, `AST-01`, `S-01`, `ML-01`), hidrólisis ácida (`R-01`), fraccionamiento Organosolv (`R-02`), filtraciones (`F-01`, `F-02`), adsorción/neutralización (`A-01`, `TN-01`, `CR-01`), fermentación C5 (`BF-01`), PSSF C6 (`R-03`, `BF-02`), clarificación (`CF-01`) y digestor anaerobio (`DA-01`).
   - Genera las tablas de entrada exactas (solo componentes convencionales en fase fluida: $\text{H}_2\text{O}$, $\text{EtOH}$, $\text{CO}_2$, $\text{CH}_4$, furfural, ác. acético) para las unidades de separación.
2. **Bloque 2 — ChemCAD (Termodinámica VLE rigurosa — NRTL):**
   - **Destilación (`Z-01` y `Z-02`):** cálculo *Shortcut* inicial (etapas mínimas $N_{\text{min}}$, reflujo mínimo $R_{\text{min}}$, plato óptimo de alimentación) seguido de simulación rigurosa **SCDS / Tower** para fijar cargas térmicas de condensador y hervidor (`E-05`), perfiles de temperatura y pureza azeotrópica (≈ 93 % p/p).
   - **Flash (`V-101`) y Absorción (`SC-01`, `A-02`):** equilibrio vapor-líquido a presión (`1,2 bar` en flash, `8,0 bar` en *water scrubbing* de biogás).
   - **Intercambiadores de calor (`E-01..E-06`):** balances entálpicos rigurosos y verificación de curvas de enfriamiento/calentamiento.
3. **Cierre global:** Los resultados de consumo térmico y reciclos de ChemCAD se devuelven al script maestro en Python para cerrar el balance global de energía (caldera `Q-01` y torre `CTW-01`) y exportar automáticamente las tablas del Apartado 5.3 y del Anexo 7.1.
- [ ] Consultar con el tutor si aprueba la arquitectura híbrida **Python + ChemCAD** (o si prefiere un bloque específico en Aspen Plus).

### Inventario de Componentes para ChemCAD y Bibliografía de Propiedades

#### 1. Componentes convencionales (incluidos en la base de datos estándar DIPPR de ChemCAD)
> *Nota:* Si se adopta la **Opción A (híbrida Python + ChemCAD)**, en ChemCAD **solo hace falta introducir este bloque** (corrientes fluidas clarificadas para `V-101`, `Z-01`, `Z-02`, `SC-01`, `A-02` e intercambiadores con modelo **NRTL** o **UNIQUAC**):
- **Fase líquida/vapor principal:** Agua ($\text{H}_2\text{O}$), Etanol ($\text{C}_2\text{H}_5\text{OH}$).
- **Gases de fermentación, biogás y combustión:** Dióxido de carbono ($\text{CO}_2$), Metano ($\text{CH}_4$), Nitrógeno ($\text{N}_2$), Oxígeno ($\text{O}_2$).
- **Reactivos, sales e inhibidores volátiles:** Ácido sulfúrico ($\text{H}_2\text{SO}_4$), Amoniaco ($\text{NH}_3$), Acido acetico ($\text{CH}_3\text{COOH}$), Furfural ($\text{C}_5\text{H}_4\text{O}_2$), Sulfato de amonio ($(\text{NH}_4)_2\text{SO}_4$, sólido/electrolito).

#### 2. Azúcares monoméricos e intermedios solubles (verificar en la versión de ChemCAD; si faltan, crear como *User Added*)
- D-Glucosa ($\text{C}_6\text{H}_{12}\text{O}_6$), D-Xilosa ($\text{C}_5\text{H}_{10}\text{O}_5$), D-Galactosa ($\text{C}_6\text{H}_{12}\text{O}_6$), 5-Hidroximetilfurfural / HMF ($\text{C}_6\text{H}_6\text{O}_3$).

#### 3. Componentes sólidos lignocelulósicos y biológicos NO presentes en la base estándar (*User Added Components*)
> *Solo necesarios si se decide simular todo el diagrama dentro de ChemCAD (Opción B):*
- **Glucano / Celulosa** (unidad monomérica $\text{C}_6\text{H}_{10}\text{O}_5$, M = 162,14 g/mol).
- **Galactano** (unidad monomérica $\text{C}_6\text{H}_{10}\text{O}_5$, M = 162,14 g/mol).
- **Xilano / Hemicelulosa** (unidad monomérica $\text{C}_5\text{H}_8\text{O}_4$, M = 132,11 g/mol).
- **Lignina** (polímero aromático; suele representarse con la fórmula empírica monomérica del NREL).
- **Extractivos orgánicos** (fracción soluble de hoja/poda; en modelos NREL se aproxima habitualmente mediante un ácido orgánico/azúcar representante o componente *pseudo-soluble*).
- **Cenizas minerales** (inertes; suelen modelarse como $\text{SiO}_2$ o $\text{CaO}$ sólido inerte ya disponible en base de datos).
- **Biomasa microbiana y enzimas** (*S. cerevisiae*, *E. coli*, *Cellic CTec2*, modelados con la fórmula empírica estándar de biomasa celular del NREL).

#### 4. Propiedades mínimas requeridas en ChemCAD (*User Added*) y bibliografía verificada
Para crear correctamente los sólidos del Grupo 3 en ChemCAD (`Thermophysical` → `New Component` / `Solid`), las propiedades mínimas indispensables para cerrar balances de materia y energía son: **peso molecular ($M$)**, **densidad sólida ($\rho_s$)**, **capacidad calorífica sólida ($C_{p,s}(T)$)**, **entalpía estándar de formación ($\Delta H_f^\circ$ a 298,15 K)** y **presión de vapor nula** (para impedir su paso a fase vapor).

**Bibliografía de referencia verificada para extraer estas propiedades (sin inventar constantes):**
1. **Wooley, R. J., & Putsche, V. L. (1996).** *Development of an ASPEN PLUS Physical Property Database for Biofuels Components*. National Renewable Energy Laboratory, **NREL/TP-425-20685** (DE96007902, disponible en [OSTI.gov](https://www.osti.gov/)). *Fuente primaria estándar con las tablas de $M$, $\rho_s$, $C_{p,s}$, $\Delta H_f^\circ$ y $\Delta G_f^\circ$ para celulosa/glucano, xilano, lignina, glucosa, xilosa, extractivos, biomasa celular y enzimas.*
2. **Humbird, D., Davis, R., Tao, L., Kinchin, C., Hsu, D., Aden, A., et al. (2011).** *Process Design and Economics for Biochemical Conversion of Lignocellulosic Biomass to Ethanol: Dilute-Acid Pretreatment and Enzymatic Hydrolysis of Corn Stover*. **NREL/TP-5100-47764**. *Actualización de la base de propiedades NREL, estequiometrías de hidrólisis/fermentación, digestión anaerobia y cogeneración.*
3. **Jafari-Gohargan, M., Mohammadi, M., Mehrabani-Zeinabad, A., & Karimi, K. (2026).** *(Cita `Jafari-Gohargan2026` en `Referencias.bib`)* — Composición estructural específica de las biomasas del olivar (`B-1`, `B-2`, `B-4`) y rendimientos de proceso.
4. **Poling, B. E., Prausnitz, J. M., & O'Connell, J. P. (2001).** *The Properties of Gases and Liquids* (5.ª ed., McGraw-Hill) / **DIPPR 801** — Propiedades termofísicas y parámetros de equilibrio para componentes orgánicos convencionales e inhibidores (furfural, HMF, ácido acético).

- [x] **Propiedades extraídas y verificadas directamente de los PDFs oficiales** (`Wooley & Putsche, 1996`, Tabla 2 p. 3, Apéndice D p. 29 y Apéndice E p. 31; `Humbird et al., 2011`, p. 14).
- [x] **Manual completo de parámetros, reacciones, conversiones y especificaciones de columnas** consolidado en [17_Parametros_Ecuaciones_Simulacion_Literatura.md](17_Parametros_Ecuaciones_Simulacion_Literatura.md).

#### 5. Tablas de Propiedades Extraídas (Listas para ChemCAD *User Added* / Python)

> **Convención de ecuaciones (Apéndice E, p. 31 de Wooley & Putsche, 1996):**
> - Volumen molar sólido (`VSPOLY`): $V_s = C_1$ (m³/kmol) (constante en $298.15 \le T \le 1000\;\text{K}$), de donde $\rho_s = M / V_s$.
> - Capacidad calorífica del sólido (`CPSPO1`): $C_{p,s}(T) = C_1 + C_2 T$ (J/(kmol·K)) en $298.15 \le T \le 1000\;\text{K}$.
> - Isómeros (p. 2 de Wooley & Putsche, 1996): todos los polímeros/azúcares C6 (**galactano / galactosa**) emplean las propiedades de **celulosa (glucano) / glucosa**, y todos los C5 las de **xilano / xilosa**.

**Tabla A — Sólidos lignocelulósicos y biológicos (`Solid`, Apéndice D, p. 29 de Wooley & Putsche, 1996):**

| Componente (ID NREL) | Fórmula (unidad monomérica) | $M$ ($\text{kg/kmol}$) | $\Delta H_{f,s}^\circ$ (298,15 K, $\text{J/kmol}$) | $V_s$ ($\text{m}^3/\text{kmol}$) | $\rho_s$ ($\text{kg/m}^3$) | $C_{p,s}(T) = C_1 + C_2 T$ ($\text{J/(kmol}\cdot\text{K)}$) | $C_{p,s}$ a 298,15 K ($\text{kJ/(kg}\cdot\text{K)}$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Glucano / Celulosa** (`CELLULOS`)\* | $\text{C}_6\text{H}_{10}\text{O}_5$ | `162,1436` | `-976.362.000` | `0,106` | `1.529,7` | `-11.704 + 672,07 T` | `1,164` |
| **Xilano / Hemicelulosa** (`XYLAN`) | $\text{C}_5\text{H}_8\text{O}_4$ | `132,117` | `-762.416.000` | `0,0864` | `1.529,1` | `-9.529,9 + 547,25 T` | `1,163` |
| **Lignina** (`LIGNIN`) | $\text{C}_{7,3}\text{H}_{13,9}\text{O}_{1,3}$ | `122,493` | `-1.592.659.000` | `0,0817` | `1.499,3` | `31.431,7 + 394,427 T` | `1,217` |
| **Enzima celulasa** (`CELLULAS`) | $\text{CH}_{1,57}\text{N}_{0,29}\text{O}_{0,31}\text{S}_{0,007}$ | `22,8398` | `-74.944.000` | `0,0152` | `1.502,6` | `35.533` (cte.) | `1,556` |
| **Biomasa celular** (`BIOMASS`) | $\text{CH}_{1,64}\text{N}_{0,23}\text{O}_{0,39}\text{S}_{0,0035}$ | `23,238` | `-97.133.800` | `0,01549` | `1.500,2` | `35.910` (cte.) | `1,545` |
| **Microorganismo** (`ZYMO`) | $\text{CH}_{1,8}\text{O}_{0,5}\text{N}_{0,2}$ | `24,6264` | `-130.500.000` | `0,0164` | `1.501,6` | `38.409` (cte.) | `1,560` |

*\*Nota: **Galactano** ($\text{C}_6\text{H}_{10}\text{O}_5$) toma las mismas propiedades que `CELLULOS`. Las **cenizas** (`ASH`) se modelan como $\text{SiO}_2$ o $\text{CaO}$ sólido inerte de la base estándar de ChemCAD.*

**Tabla B — Azúcares monoméricos y sólidos solubles en fase acuosa (`Liquid aqueous`, Apéndice D, p. 29 de Wooley & Putsche, 1996):**

| Componente (ID NREL) | Fórmula | $M$ ($\text{kg/kmol}$) | $T_c$ ($\text{K}$) | $P_c$ ($\text{Pa}$) | $V_c$ ($\text{m}^3/\text{kmol}$) | $\omega$ | $\Delta H_{f,\text{IG}}^\circ$ ($\text{J/kmol}$) | $C_{p,l}$ ($\text{J/(kmol}\cdot\text{K)}$) | $Z_{RA}$ (Rackett) | $\Delta H_{\text{vap}}$ a 298 K ($\text{J/kmol}$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Glucosa** (`GLUCOSE`)\* | $\text{C}_6\text{H}_{12}\text{O}_6$ | `180,16` | `1.011,1` | `6.200.000` | `0,4165` | `2,5674` | `-1.256.903.000` | `207.431` | `0,35852` | `502.000` |
| **Xilosa** (`XYLOSE`) | $\text{C}_5\text{H}_{10}\text{O}_5$ | `150,132` | `890,42` | `6.577.700` | `0,3425` | `2,3042` | `-1.040.020.000` | `172.857` | `0,29936` | `4.186.800` |
| **Extractivos / Solubles** (`SOLSLDS`)\*\* | $\text{CH}_{1,48}\text{O}_{0,019}\text{S}_{0,0013}$ | `16,5844` | `1.011,1` | `6.200.000` | `0,4165` | `2,5674` | `-47.540.000` | `19.094` | `0,09908` | `4.186.800` |

*\*Nota: **Galactosa** ($\text{C}_6\text{H}_{12}\text{O}_6$) usa las mismas propiedades que `GLUCOSE`. \*\*En **Humbird et al. (2011, p. 14)** los extractivos acuosos/etanólicos se simplifican a una composición orgánica media $\text{CH}_2\text{O}$ (azúcares, polialcoholes y ácidos orgánicos) o bien se descuentan al trabajar en la base estructural normalizada de `Jafari-Gohargan2026`.*



