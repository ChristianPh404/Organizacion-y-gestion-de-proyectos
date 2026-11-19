# Sistema SCADA 3D / HMI — Biorrefinería Oleícola (TFG)

Prototipo visual e interfaz de supervisión **SCADA / HMI en 3D** para la **Biorrefinería Oleícola por Vía Enzimática y Organosolv** ($120\,000\text{ t b.s./año}$, Parcela Industrial P.I. San Isidro, Loja, Granada).

> **Estado actual:** Maqueta visual 3D e interfaz de proceso operativa con **datos preliminares**. Preparada para vincular directamente los balances definitivos de materia y energía mediante importación de archivo Excel (`.xlsx` / `.csv`) o editando el objeto `PROCESS_STREAMS_DATA` en `index.html`.

---

## Arquitectura de Áreas Representadas en 3D

1. **ÁREA 100 — Recepción, Silos y Acondicionamiento (`CT-01`, `S-01`, `T-01`, `TR-01`)**
   - 3 silos de almacenamiento de biomasa (Hueso B-1, Hoja B-2 y Madera de Poda B-4), cinta transportadora, secador rotativo, triturador y tamiz rotativo.
2. **ÁREA 200 — Hidrólisis Ácida y Detoxificación (`R-01`, `E-04`, `F-01`, `A-01`)**
   - Reactor ácido ($\text{H}_2\text{SO}_4$ diluido, $128\,^\circ\text{C}$, $2{,}5\text{ bar}$), intercambiador de enfriamiento ($128 \to 50\,^\circ\text{C}$), filtro prensa y columnas de adsorción en carbón activo.
3. **ÁREA 300 — Fraccionamiento Organosolv y Lignina (`R-02`, `V-101`, `F-02`, `C-01`)**
   - Reactor etanol/agua, separador flash, filtración de pulpa celulósica, precipitación y centrifugado de lignina técnica.
4. **ÁREA 400 — Hidrólisis Enzimática y Fermentación C5/C6 (`R-03`, `BF-01`, `BF-02`)**
   - Presacarificación enzimática (*Cellic CTec2*, $50\,^\circ\text{C}$), fermentación de pentosas (*E. coli* SL100, $37\,^\circ\text{C}$) y fermentación SSF de hexosas (*S. cerevisiae*, $35\,^\circ\text{C}$).
5. **ÁREA 500 — Destilación, Deshidratación y Cristalización (`Z-01`, `E-01`, `E-05`, `A-03A/B`, `CR-01`)**
   - Columna de rectificación, condensador, hervidor, tamices moleculares de zeolita ($99{,}5\%\text{ p/p}$) y cristalizador de sulfato de amonio.
6. **ÁREA 600 — Digestión Anaerobia y Cogeneración (`DA-01`, `A-02`, `Q-01`)**
   - Digestor anaerobio de vinazas/efluentes, columna de lavado/absorción de biogás y caldera de cogeneración de vapor y electricidad.

---

## Cómo Usar / Habilitar Balances Definitivos

- **En navegador o GitHub Pages:** Abre directamente `index.html` o publica este directorio mediante **Settings $\to$ Pages** en GitHub.
- **Carga directa desde Excel:** Pulsa **"Exportar Plantilla .xlsx"** en la cabecera para descargar el libro de corrientes con las columnas esperadas (`Corriente, Origen, Destino, Caudal_kgh, Temp_C, Presion_bar, Fase, Composicion_Principal`). Cuando completes tus balances reales, arrastra el archivo sobre la ventana o usa **"Cargar Balances (.xlsx)"**.
