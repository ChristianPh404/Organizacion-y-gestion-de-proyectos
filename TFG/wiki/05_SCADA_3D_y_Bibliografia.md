# 05 — Visor SCADA 3D / HMI y Marco Normativo-Bibliográfico

[⬅ Planos AutoCAD y Modificaciones](04_Planos_AutoCAD_y_Modificaciones.md) | [Índice del Segundo Cerebro](00_INDICE_SEGUNDO_CEREBRO.md) | [Siguiente: Hoja de Ruta y Pendientes ➡](06_Hoja_Ruta_y_Pendientes.md)

---

## 1. Gemelo Digital / Interfaz SCADA 3D (`SCADA_Biorrefineria/`)

En [SCADA_Biorrefineria/index.html](../SCADA_Biorrefineria/index.html) se encuentra operativo el visor interactivo 3D de supervisión DCS/HMI dividido en 6 áreas tecnológicas:
- **ÁREA 100:** Recepción, Silos (`SL-01..03`) y Acondicionamiento (`CT-01`, `S-01`, `T-01`, `TR-01`).
- **ÁREA 200:** Hidrólisis Ácida y Detoxificación (`R-01`, `E-04`, `F-01`, `A-01`).
- **ÁREA 300:** Fraccionamiento Organosolv y Precipitación de Lignina (`R-02`, `V-101`, `F-02`, `C-01`).
- **ÁREA 400:** Presacarificación Enzimática y Fermentación C5/C6 (`R-03`, `BF-01`, `BF-02`).
- **ÁREA 500:** Destilación, Tamices Moleculares y Cristalización (`Z-01`, `E-01`, `E-05`, `A-03A/B`, `CR-01`).
- **ÁREA 600:** Digestión Anaerobia UASB y Cogeneración (`DA-01`, `A-02`, `Q-01`).

### Flujo de trabajo para conectar tus balances finales o maqueta 3D
1. **Balances desde Excel:** Usa el botón *"Exportar Plantilla .xlsx"* del visor para rellenar las corrientes definitivas (`Corriente, Origen, Destino, Caudal_kgh, Temp_C, Presion_bar, Fase, Composicion_Principal`) y arrástralo directamente sobre el navegador.
2. **Modelo 3D desde AutoCAD Plant 3D:** Modela en metros (`m`) cerca de `(0,0,0)` nombrando los bloques/capas por su Tag oficial y exporta con `FBXEXPORT` a `biorrefineria_loja.fbx` (ver guía detallada en [INSTRUCCIONES_AUTOCAD_3D.md](../SCADA_Biorrefineria/INSTRUCCIONES_AUTOCAD_3D.md)).

---

## 2. Normativa Técnica de Ingeniería Aplicada en el TFG

| Ámbito | Norma / Reglamento Oficial | Aplicación Directa en el Proyecto |
| :--- | :--- | :--- |
| **Diagramas PFD / BFD** | `UNE-EN ISO 10628-1:2015` y `10628-2:2012` | Simbología normalizada de equipos, jerarquía de grosores de tuberías y sentidos de flujo. |
| **Instrumentación P&ID** | `ANSI / ISA-5.1-2009` e `IEC 62424` | Globos de instrumentos, nomenclatura `TT/TIC/TCV`, `PIC`, `LIC`, `pHIC`, `PDI`, `SC`. |
| **Cajetines de Planos** | `UNE-EN ISO 7200:2004` / `ISO 5457` | Carátula oficial UGR en esquina inferior derecha compatible con plegado A4. |
| **Almacenamiento Químico** | `RD 656/2017` (Reglamento APQ: `ITC MIE APQ-1/6`) | Cubetos, distancias ATEX de bioetanol anhidro (`TK-01/02`), ácido sulfúrico y amoníaco. |
| **Calidad Bioetanol** | `UNE-EN 15376` | Pureza anhidra $>99,5\%\text{ p/p}$ (agua $<0,3\%$) mediante tamices moleculares `A-03A/B`. |
| **Biocarburantes 2G** | `Directiva (UE) 2023/2413` (RED III) y `RD 611/2026` | Cómputo doble e incentivos para residuos lignocelulósicos del Anexo IX-A. |
| **Urbanismo Industrial** | `PGOU de Loja` (P.I. San Isidro) | Ocupación $56,0\% < 70\%$, retranqueos $8\text{ m}$ viales / $5\text{ m}$ linderos, $85$ plazas parking. |

---

## 3. Artículos Científicos de Cabecera (`TFG/Articulos/`)

1. **Jafari-Gohargan et al. (2026):** *Techno-economic analysis of sustainable biofuel production from whole olive waste* — Base de simulación Aspen Plus para los escenarios `B-1..B-5`, balances multibiomasa, 6 columnas, precios y $C_{\text{mín}} = 88.000\text{ t/año}$.
2. **Romero-García et al. (2022):** *Ethanol production from olive stones using different process strategies* (*Energy*) — Condiciones óptimas de hidrólisis ácida ($128\,{}^{\circ}\text{C}$, $10,5\%\text{ H}_2\text{SO}_4$), fermentación C5 con *E. coli* SL100 ($96\text{ h}$) y PSSF C6 con *S. cerevisiae* ($52\text{ h}$; $162,2\text{ kg EtOH/t}$).
3. **Padilla-Rascón et al. (2022):** *An integrated olive stone biorefinery based on a two-step fractionation strategy* — Fraccionamiento secuencial ácido + organosolv ($52,5\%$ deslignificación).
4. **Tormos-Belda (2022):** *Study of biological detoxification of lignocellulose hydrolysate* — Detoxificación previa con carbón activo / resinas antes de neutralizar ($>90\%$ eliminación de furfural y $>95\%$ de acético).
5. **Morán-Alarcón et al. (2026) & Ronda et al. (2027):** Disponibilidad nacional de biomasas del olivar y logística de transporte pesado ($1,3079\text{ €/km}$, radio óptimo $<65\text{ km}$).
