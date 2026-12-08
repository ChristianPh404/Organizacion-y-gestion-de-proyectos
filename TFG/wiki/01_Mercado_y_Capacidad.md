# 01 — Estudio de Mercado, Estacionalidad y Capacidad Nominal

[⬅ Volver al Índice del Segundo Cerebro](00_INDICE_SEGUNDO_CEREBRO.md) | [Siguiente: Localización e Implantación ➡](02_Localizacion_y_Parcela_Loja.md)

---

## 1. Síntesis Estratégica del Mercado

- **Oportunidad industrial detectada:** En España operan 4 plantas de bioetanol 1G cerealista (*Vertex Bioenergy*, ~500 kt/año, 99,19 % materias primas alimentarias) y **0,00 % de bioetanol avanzado 2G**. En Andalucía existen 11 plantas de biodiésel/HVO pero **cero fábricas de bioetanol**, por lo que las refinerías de ETBE de San Roque (Cádiz) y Palos de la Frontera (Huelva) importan el 100 % del etanol consumido (`Informe MIEA 2026`, AAE).
- **Marco regulatorio impulsor:** Directiva RED III (`UE 2023/2413`), Reglamento de Ejecución `UE 2026/2047` y `Real Decreto 611/2026` (subobjetivos obligatorios de biocarburantes avanzados de Anexo IX-A).
- **Modelos econométricos OGP validados (`estudio_mercado2.pdf`):**
  - **Jackson-Black (CNA España 2017–2025):** $j = 0,9498$, $Q_0 = 249,65\text{ kt}$, $R^2 = 0,9977 \rightarrow$ CNA proyectado: $237,38\text{ kt}$ (2026) y $233,97\text{ kt}$ (2027).
  - **Massey-Black (Precios DOUE 2023–2025):** Venta UE proyectada 2026 = $991,66\text{ €/t}$; Importación = $842,12\text{ €/t}$.
  - **Precio de diseño bioetanol 2G:** $1.200\text{ \$/t}$ ($\approx 1.100,92\text{ €/t}$ a $1,09\text{ \$/€}$), lo que supone una prima verde conservadora del $+11,0\%$ ($+109\text{ €/t}$) sobre el etanol 1G.

---

## 2. Disponibilidad de Biomasa en el Triángulo Córdoba–Granada–Jaén

| Fracción Biomásica | Código | Humedad Recepción | Recurso Neto Eje (`t b.s./año`) | Demanda Planta (`t b.s./año`) | Demanda Húmeda (`t/año`) | Cuota Captación |
| :--- | :---: | :---: | ---: | ---: | ---: | ---: |
| **Hueso de aceituna** | `B-1` | 8 % | 339.602 | **15.000** | 16.304 | 4,42 % |
| **Hoja de olivo (almazara)** | `B-2` | 40 % | 311.038 | **40.000** | 66.667 | 12,86 % |
| **Madera de poda mecanizable** | `B-4` | 20 % | 583.411 | **65.000** | 81.250 | 11,14 % |
| **TOTAL MULTIBIOMASA (`B-5*`)** | `B-5*` | — | **1.234.051** | **120.000** | **164.221** *(bruta)* | **9,72 %** |

> **Exclusión justificada del orujo (`B-3`):** Se descarta por alto contenido en cenizas (3,4–9,1 %), elevado consumo de vapor LP en desolventización y competencia directa con orujeras existentes.
> **Superación de Capacidad Mínima Viable ($C_{\text{mín}}$):** $120.000\text{ t b.s./año}$ frente a $C_{\text{mín, B-5}} = 88.000\text{ t/año}$ (**$+36,36\%$ de margen de seguridad económica**).

---

## 3. Operación Secuencial por Campañas y Caudales Envolventes ($Q_{\text{máx}}$)

La planta opera **6.936 h/año** ($289\text{ días hábiles}$ en tres turnos, reservando $1.824\text{ h/año}$ para vacaciones obligatorias en agosto, festivos y paradas técnicas) en campañas monobiomasa secuenciales a caudal seco constante de **$17.301\text{ kg b.s./h}$ ($17,30\text{ t b.s./h}$)**:
- **Campaña Hueso (`B-1`):** $867\text{ h/año}$ exactas (Stock máx. silos: $11.500\text{ t b.s.}$).
- **Campaña Hoja (`B-2`):** $2.312\text{ h/año}$ exactas (Pulmón nave cubierta: $9.554\text{ t b.s.}$).
- **Campaña Madera (`B-4`):** $3.757\text{ h/año}$ exactas (Parque astilla/tronco: $41.581\text{ t b.s.}$).

### Caudales punta que gobiernan el dimensionamiento de equipos ($Q_{\text{máx}}$)

| Unidad / Corriente Crítica | Campaña Gobernante | Caudal Envolvente $Q_{\text{máx}}$ | Observación de Diseño (+10–15 % seguridad) |
| :--- | :---: | ---: | :--- |
| Recepción y cinta `CT-01` | Hoja (`B-2`, 40 % hum.) | **$28.835\text{ kg/h}$** | Alimentación húmeda máxima |
| Agua evaporada en secador `S-01` | Hoja (`B-2` $\to$ 8 % hum.) | **$10.030\text{ kg/h}$** | Secado térmico hasta 8 % humedad |
| Bioetanol 2G anhidro (`Z-01` / `A-03A/B`) | Madera (`B-4`) | **$2.523\text{ kg/h}$** ($3.196\text{ L/h}$) | Pureza $>99,5\%\text{ p/p}$ (EN 15376) |
| Lignina técnica pura (`F-02` / `C-01`) | Hueso (`B-1`) | **$2.414\text{ kg/h}$** | Precipitación Organosolv (90 % pureza) |
| Fracción sólida rica en lignina | Madera (`B-4`) | **$15.278\text{ kg/h}$** | Valorización térmica (`Q-01`) / pellets |
| Biogás depurado (`DA-01` / `A-02`) | Hoja (`B-2`) | **$5.241,9\text{ m}^3\text{/h}$** | Digestor UASB + *water scrubbing* (10 bar) |
| $\text{CO}_2$ biogénico licuado | Hoja (`B-2`) | **$8.849\text{ kg/h}$** | Desorbedor de $\text{CO}_2$ (>98 % pureza) |
| Vapor alta presión HP (`Q-01`) | Hueso (`B-1`) | **$119,43\text{ t/h}$** | Caldera de cogeneración |

---

## 4. Balance Anual de Productos, Insumos y Facturación (`Escenario B-5*`)

| Producto / Coproducto | Producción Anual | Precio Diseño | Ingresos Anuales (`USD`) | Cuota Mercado |
| :--- | ---: | ---: | ---: | :--- |
| **Bioetanol 2G anhidro** | $15.672\text{ t/año}$ | $1.200\text{ \$/t}$ | $\$18.806.400$ | 6,96 % CNA España / 0,314 % UE |
| **Lignina técnica pura** | $9.847\text{ t/año}$ | $630\text{ \$/t}$ | $\$6.203.610$ | Resinas fenol-formaldehído |
| **Fracción rica en lignina** | $87.747\text{ t/año}$ | $42\text{ \$/t}$ | $\$3.685.374$ | Biomasa térmica / caldera |
| **$\text{CO}_2$ biogénico** | $51.213\text{ t/año}$ | $38\text{ \$/t}$ | $\$1.946.094$ | Uso industrial / alimentario |
| **Biofertilizante sólido** | $5.173\text{ t/año}$ | $4,5\text{ \$/t}$ | $\$23.279$ | Enmienda orgánica olivar |
| **Biogás depurado** | $35.150.068\text{ m}^3\text{/año}$ | Autoconsumo | Integrado en `Q-01` | Cogeneración vapor + electricidad |
| **FACTURACIÓN BRUTA TOTAL** | — | — | **$\$30.664.757\text{/año}$** | **$\approx 28,13\text{ M€/año}$** |

- **Consumo anual de reactivos clave:** Enzima *Cellic CTec2* = $568\text{ kg/año}$ ($\$568.000$); $\text{H}_2\text{SO}_4$ = $1.107\text{ t/año}$ ($\$290.034$); $\text{NH}_3$ = $392\text{ t/año}$ ($\$117.600$). Total reactivos $\approx \$975.634\text{/año}$ ($\approx 0,90\text{ M€/año}$).

---

## Documentos Fuente Relacionados
- Memoria compilada: [estudio_mercado2.pdf](../Estudio_de_Mercado/estudio_mercado2.pdf) ([estudio_mercado2.tex](../Estudio_de_Mercado/estudio_mercado2.tex))
- Auditoría completa de fuentes: [Auditoria_Datos_y_Fuentes.md](../Estudio_de_Mercado/Auditoria_Datos_y_Fuentes.md)
- Auditoría matemática Cap. 7–9: [informe_auditoria_capitulos_7_8_9.md](../Estudio_de_Mercado/informe_auditoria_capitulos_7_8_9.md)
