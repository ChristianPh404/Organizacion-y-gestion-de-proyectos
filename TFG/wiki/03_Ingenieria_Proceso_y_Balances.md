# 03 — Ingeniería de Proceso, Cinética, Equipos y Lazos de Control

[⬅ Localización e Implantación](02_Localizacion_y_Parcela_Loja.md) | [Índice del Segundo Cerebro](00_INDICE_SEGUNDO_CEREBRO.md) | [Siguiente: Planos AutoCAD y Modificaciones ➡](04_Planos_AutoCAD_y_Modificaciones.md)

---

## 1. Criterio Metodológico de Bases Químicas (Frontera de Cálculo)

1. **Recepción, almacenamiento y acondicionamiento físico (`CT-01`, `S-01`, `T-01`, `TR-01`):**
   - Usa la **caracterización analítica integral bruta** (*Morán-Alarcón et al., 2026; Romero-García et al., 2022*) con humedades reales de campo (8 % hueso, 40 % hoja, 20 % madera), cenizas minerales y extractivos. Dimensiona silos, tolvas, molienda y evaporación en secador.
2. **Reactores, hidrólisis, fermentación y destilación (`R-01` en adelante):**
   - Usa la **base estructural reactiva normalizada de simulación en Aspen Plus** (*Jafari-Gohargan et al., 2026*): glucano, galactano, xilano y lignina estructural pura sobre el 100 % polimérico reactivo, con factor de diseño estándar del $+10\text{--}15\%$ sobre $Q_{\text{máx}}$ envolvente (sin duplicar márgenes).

---

## 2. Secuencia Tecnológica Revisada y Validada

### Etapa A — Acondicionamiento Físico
- Recepción en silos/parque $\rightarrow$ Cinta `CT-01` $\rightarrow$ Secador rotatorio `S-01` (hasta 8 % humedad) $\rightarrow$ Cinta `CT-02` $\rightarrow$ Triturador `T-01` ($1\text{--}2\text{ mm}$) $\rightarrow$ Tamiz rotativo `TR-01` (con recirculación de gruesos al molino).

### Etapa B — Hidrólisis Ácida Diluida, Enfriamiento, Lavado WIS y Detoxificación
1. **Reactor `R-01` (Hidrólisis ácida de hemicelulosa):** $T = 128\,{}^{\circ}\text{C}$, $P = 2,5\text{ bar}$ (vapor vivo), $t = 60\text{ min}$, $S/L = 33\%\text{ p/v}$, dosis $10,5\text{ g }\text{H}_2\text{SO}_4 / 100\text{ g}$ biomasa seca. Solubiliza $>85\%$ del xilano ($\approx 70\text{ g/L}$ xilosa, $\approx 1,8\text{ g/L}$ furfural, $\approx 15\text{ g/L}$ acético).
2. **Enfriador de *slurry* `E-04` (`128 °C -> 50 °C`):** Evita flasheo violento de vapor a presión atmosférica y rotura térmica de las telas del filtro prensa (*solo se representa en diagramas de flujo simbólicos / P&ID, no en diagrama de cajas `D_bloques`*).
3. **Filtro prensa `F-01` con línea de agua desmineralizada de lavado (`2:1` p/p respecto a WIS):** Separa el líquido prehidrolizado ácido de la torta sólida lavada (WIS: celulosa + lignina libre de ácido e inhibidores).
4. **Columnas de adsorción `A-01` (Carbón activo / Resinas IER) ANTES de neutralizar:** La corriente líquida de `F-01` entra **directamente a `A-01`** (retiene $>90\%$ furfural y $>95\%$ ácido acético). **Nunca neutralizar antes de `A-01`**, pues precipitarían sales colmatando el lecho adsorbente.
5. **Neutralización con $\text{NH}_3$ (`TN-01`) y Cristalización (`CR-01`):**
   $$\text{H}_2\text{SO}_4 + 2\,\text{NH}_3 \longrightarrow (\text{NH}_4)_2\text{SO}_4 \quad (\text{Sulfato de amonio fertilizante})$$

### Etapa C — Fraccionamiento Organosolv (Línea Sólida) y Fermentación Dual Separada (`BF-01` / `BF-02`)
- **Fraccionamiento Organosolv (`R-02` $\rightarrow$ Flash `V-101` $\rightarrow$ Filtro `F-02`):** Deslignificación con etanol/agua; el licor negro precipita lignina pura con agua $\rightarrow$ centrífuga `C-01` ($9.847\text{ t/año}$ lignina técnica).
- **Separación obligatoria en dos líneas biológicas independientes:**
  - **Línea C5 (`BF-01`, Pentosas):** Hidrolizado detoxificado y neutralizado $\rightarrow$ *Escherichia coli* SL100 a $T = 37\,{}^{\circ}\text{C}$, $\text{pH} = 6,5\text{--}7,0$, $t = 96\text{ h}$ ($\approx 75,5\text{ kg etanol / t hueso}$).
  - **Línea C6 (`R-03` / `BF-02`, PSSF Hexosas):** Sólido celulósico lavado + enzima *Cellic CTec2* ($40\text{ FPU/g}$, tampón citrato $\text{pH } 4,8$). Presacarificación a **$50\,{}^{\circ}\text{C}$ ($4\text{ h}$)** $\rightarrow$ **salto térmico de enfriamiento $50 \to 35\,{}^{\circ}\text{C}$** $\rightarrow$ SSF con *Saccharomyces cerevisiae* Ethanol Red a **$35\,{}^{\circ}\text{C}$ ($48\text{ h}$)** ($\approx 86,8\text{ kg etanol / t hueso}$).

### Etapa D — Deslignificación Pre-Destilación (`CF-01`), Rectificación (`Z-01`) y Zeolitas (`A-03A/B`)
1. **Centrífuga decantadora `CF-01` ANTES de `Z-01`:** Clarifica el caldo fermentado de `BF-02` extrayendo la lignina residual insoluble (que va a secador/caldera `Q-01`), evitando el taponamiento de platos y hervidor en destilación.
2. **Columna rectificadora `Z-01` + Condensador `E-01` + Tanque reflujo `TKR-01` + Hervidor de fondos `E-05`:** Concentra el bioetanol hasta el azeótropo ($\approx 93\%\text{ p/p}$) a $P = 1\text{ atm}$ ($T_{\text{cabeza}} = 78,2\,{}^{\circ}\text{C}$, $T_{\text{fondos}} = 102\,{}^{\circ}\text{C}$; vapor LP $3\text{ bar}$ en `E-05`).
3. **Tamices moleculares de zeolita 3A (`A-03A/B`, PSA):** Dos lechos cíclicos (adsorción a $3\text{ bar}$ / regeneración por vacío) que rompen el azeótropo hasta **$>99,5\%\text{ p/p}$ (bioetanol anhidro EN 15376)**.

### Etapa E — Cierre Circular: Digestión Anaerobia (`DA-01`) y Cogeneración (`Q-01`)
- **Vinazas de fondos de `Z-01` y efluentes** $\rightarrow$ Digestor anaerobio UASB `DA-01` ($37\,{}^{\circ}\text{C}$, $\text{TRH} = 15\text{--}20\text{ d}$, $\text{DQO} > 40\text{ g/L}$) $\rightarrow$ Lodos a biofertilizante y **biogás** a lavado con agua a $10\text{ bar}$ (`A-02`, separa $\text{CO}_2$ biogénico y biometano) $\rightarrow$ **Caldera mixta de biomasa/lignina y biogás `Q-01`** ($25\text{ bar}$ vapor HP a turbina + desahogo $2,5\text{--}3\text{ bar}$ vapor LP a proceso).

---

## 3. Cuadro Maestro de Equipos Críticos y Lazos ISA-5.1

| Tag | Equipo | Condiciones de Operación | Lazo de Control Principal (ISA-5.1) | Material Recomendado |
| :--- | :--- | :--- | :--- | :--- |
| `R-01` | Reactor Hidrólisis Ácida | $128\,{}^{\circ}\text{C}$, $2,5\text{ bar}$, $60\text{ min}$ | `TT-101` $\to$ `TIC-101` $\to$ `TCV-101` (vapor camisa) | AISI 316L / Alloy 20 |
| `E-04` | Enfriador de *Slurry* | $128 \to 50\,{}^{\circ}\text{C}$, agua torre $25\,{}^{\circ}\text{C}$ | `TIC-104` $\to$ `TCV-104` (agua refrigeración) | AISI 316L |
| `F-01` | Filtro Prensa Membrana | $50\,{}^{\circ}\text{C}$, agua lavado desmin. $2:1$ | `PDI-101` (fin de ciclo y lavado automático) | PP virgen / acero revestido |
| `A-01` | Columnas Carbón Activo / IER | $40\text{--}50\,{}^{\circ}\text{C}$, $1,5\text{ bar}$, previo a $\text{NH}_3$ | `FI-101` + control analítico HPLC saturación | AISI 316L / PRFV liner |
| `BF-01` | Biorreactor CSTR Pentosas | $37\,{}^{\circ}\text{C}$, $\text{pH } 6,5\text{--}7,0$, $96\text{ h}$ (*E. coli*) | `TIC-201`, `pHIC-201` (dosificación $\text{NH}_3$) | AISI 304 / 316L sanitario |
| `BF-02` | Biorreactor PSSF Hexosas | $50\,{}^{\circ}\text{C}$ ($4\text{ h}$) $\to 35\,{}^{\circ}\text{C}$ ($48\text{ h}$) | `TIC-202` (salto térmico programado $50 \to 35\,{}^{\circ}\text{C}$) | AISI 316L pulido ($R_a < 0,8\,\mu\text{m}$) |
| `CF-01` | Decanter Centrífugo Lignina | $3.000 \times g$, **previo a `Z-01`** | `SC-301` (par/velocidad tornillo diferencial) | Acero inoxidable Dúplex |
| `Z-01` | Columna Rectificadora Etanol | $1,0\text{ atm}$, $78,2\,{}^{\circ}\text{C}$ cab. / $102\,{}^{\circ}\text{C}$ fon. | `PIC-401`, `LIC-401`, `TIC-401` plato sensible | AISI 304 / 316L |
| `E-05` | Hervidor (*Thermosiphon*) | $105\,{}^{\circ}\text{C}$, vapor LP $3\text{ bar}$ de `Q-01` | `TCV-405` gobernada por `TIC-401` | Tubos AISI 316L / carcasa AC |
| `A-03A/B` | Tamices Moleculares Zeolita 3A | PSA cíclico $3\text{ bar}$ / vacío ($>99,5\%$) | Secuenciador PLC/DCS válvulas temporizadas | Acero al carbono (ATEX) |
| `DA-01` | Digestor Anaerobio UASB | Mesófilo $37\,{}^{\circ}\text{C}$, $\text{TRH } 15\text{--}20\text{ d}$ | `TIC-501`, `PIC-501` campana gas, analizador $\text{CH}_4$ | Hormigón epóxico / vitrificado |
| `Q-01` | Caldera Biomasa + Biogás | Vapor HP $25\text{ bar}$ / LP $2,5\text{--}3\text{ bar}$ | `BMS` + `PIC` colector vapor + $\text{O}_2$ humos | Parrilla vibrante + quemador gas |

---

## Documentos Fuente Relacionados
- Base técnica PFD/P&ID: [Base_Conocimiento_Proceso_PID.md](../Base_Conocimiento_Proceso_PID.md)
- Modelado y balances experimentales: [Memoria_ingenieria_y_mercado.md](../Memoria_ingenieria_y_mercado.md)
- Contexto general y precios: [contexto_proyecto.md](../contexto_proyecto.md)
- Excel maestro de modificaciones: [Plan_Modificaciones_AutoCAD_TFG.xlsx](../Plan_Modificaciones_AutoCAD_TFG.xlsx)
