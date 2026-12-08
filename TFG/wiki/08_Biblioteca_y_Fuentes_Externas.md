---
tipo: fuente
area: bibliografia
estado: activo
actualizado: 2026-11-29
fuentes: ["F:\\universidad\\Mi_TFG", "F:\\universidad\\libros_auxiliares_para_tfg"]
---

# 08 — Biblioteca Técnica y Fuentes Externas (`Mi_TFG` y `libros_auxiliares_para_tfg`)

[⬅ Índice (`index.md`)](index.md) | [Segundo Cerebro](00_INDICE_SEGUNDO_CEREBRO.md) | [Motor de Cálculo Python ➡](09_Motor_Calculo_Python_y_Bases_Datos.md)

> **Regla `raw` (Karpathy LLM Wiki):** Estas carpetas son fuentes primarias inmutables. Este catálogo permite a cualquier agente localizar el libro o artículo exacto sin escanear el disco completo.

> [!WARNING] Alerta de archivo duplicado en `Mi_TFG\plano\`
> En `F:\universidad\Mi_TFG\plano\Fatima.dwg` existe una **copia antigua** del plano. El archivo maestro actualizado (con `MPRE`, `D_bloques`, `Actividades`, `Espacios` y `auxiliares`) es siempre `F:\universidad\4º\proyectos\Organizacion y gestion de proyectos\Planos_DWG\Fatima.dwg`.

---

## 1. Mapa de Libros por Fase del TFG (Qué consultar en cada capítulo)

### A. Diseño de Procesos, Balances, Dimensionamiento y Costes (CAPEX / OPEX)
| Libro / Manual | Ruta (`raw`) | Para qué usarlo en el TFG |
| :--- | :--- | :--- |
| **Turton et al. (2018), 5ª ed.** *Analysis, Synthesis, and Design of Chemical Processes* | `F:\universidad\libros_auxiliares_para_tfg\Analysis, Synthesis, and Design of Chemical Processes...pdf` | **Biblia de CAPEX/OPEX y CAPCOST:** correlaciones de coste de equipos ($C_p^0$, factores de material/presión $F_{BM}$), PFD/P&ID, heurísticos de diseño y evaluación económica (`VAN`/`TIR`). |
| **Al-Malah (2016)** *Aspen Plus* + *Study Guide Aspen Plus Expert* + *Aspen ProMV* | `F:\universidad\libros_auxiliares_para_tfg\aspen\` | Simulación de columnas de destilación (`Z-01`), recuperación Organosolv, propiedad termodinámica NRTL/UNIQUAC y análisis de sensibilidad. |
| **Corsano et al.** *Mathematical Modelling Approaches for Optimization* + `optimizacion_procesos.pdf` + **Rice & Do (2023)** | `F:\universidad\libros_auxiliares_para_tfg\` | Optimización de procesos químicos, modelado matemático de reactores y balances dinámicos. |

### B. Bioetanol Lignocelulósico y Bioprocesos (`R-01`, `R-02`, `BF-01`, `BF-02`, `DA-01`)
| Libro / Manual | Ruta (`raw`) | Para qué usarlo en el TFG |
| :--- | :--- | :--- |
| **Shijie Liu (2020), 3ª ed.** *Bioprocess Engineering: Kinetics, Sustainability, and Reactor Design* | `F:\universidad\Mi_TFG\Libros\Bioprocess engineering...pdf` | **Diseño riguroso de biorreactores (`BF-01`, `BF-02`):** cinética enzimática y microbiana, transferencia de oxígeno/calor, agitación y escalado industrial. |
| **Wyman (2018)** *Handbook on Bioethanol: Production and Utilization* | `F:\universidad\Mi_TFG\Bioetanol\Handbook on Bioethanol...pdf` | Referencia clásica de pretratamiento ácido, hidrólisis enzimática, SSF/PSSF y destilación/tamices moleculares de bioetanol. |
| **Amarasekara (2013)** *Handbook of Cellulosic Ethanol* | `F:\universidad\Mi_TFG\Bioetanol\Handbook of Cellulosic Ethanol...pdf` | Inhibidores (furfural, HMF, ácido acético), detoxificación (`A-01`) y fermentación de pentosas/hexosas. |
| **Konur** *Bioethanol Fuel Production Processes II* + **Brienzo** *Bioethanol and Beyond* | `F:\universidad\Mi_TFG\Bioetanol\` | Comparativa de procesos 2G, valorización de lignina y coproductos de biorrefinería. |
| **Hussain & Srivastava (2026)** *Waste Derived Catalysts* | `F:\universidad\Mi_TFG\Libros\Waste Derived Catalysts...pdf` | Referencia complementaria sobre catálisis sostenible derivada de residuos. |

### C. Control de Procesos, P&ID, Optimización Dinámica y SCADA
| Libro / Manual | Ruta (`raw`) | Para qué usarlo en el TFG |
| :--- | :--- | :--- |
| **Seborg, Edgar, Mellichamp (2017), 4ª ed.** *Process Dynamics and Control* | `F:\universidad\libros_auxiliares_para_tfg\Process Dynamics and Control...pdf` | Estrategias de control de columnas (`Z-01`), reactores exotérmicos/encamisados (`R-01`, `BF-02`), sintonización PID y lazos en cascada para el P&ID. |
| **Roca Cusidó (2023)** *Control automático de procesos industriales* | `F:\universidad\Mi_TFG\Bioetanol\Control automático de procesos industriales...pdf` | Prácticas en español de instrumentación `ISA-5.1`, válvulas de control y lazos industriales. |
| **GEKKO Documentation** + *Self-Oscillating Biosystems PI/PID* | `F:\universidad\Mi_TFG\gekko-readthedocs-io-en-latest.pdf` | Simulación dinámica y control MPC/PID en Python (ideal para conectar con `TFG\Programacion`). |
| **Himmelblau (1978)** *Fault Detection and Diagnosis* + **Brodsky & Radvanovsky (2016)** *SCADA Security* | `F:\universidad\libros_auxiliares_para_tfg\` y `\scada\` | Diagnóstico de fallos y arquitectura de seguridad para tu gemelo digital (`SCADA_Biorrefineria`). |

### D. Seguridad Industrial, ATEX, Calidad y CAD
| Libro / Manual | Ruta (`raw`) | Para qué usarlo en el TFG |
| :--- | :--- | :--- |
| **Storch de Gracia & García Martín (2010)** *Seguridad industrial en plantas químicas y energéticas* | `F:\universidad\libros_auxiliares_para_tfg\Seguridad industrial...pdf` | **Estudio de seguridad del TFG:** clasificación de zonas ATEX (Área 6 etanol/biogás), HAZOP, cubetos APQ y distancias de seguridad. |
| **Manuales Lean Six Sigma (White & Green Belt)** + Ding & Zhan + El-Haik | `F:\universidad\libros_auxiliares_para_tfg\green_belt\` | Control estadístico de calidad en laboratorio (Área 10) y análisis de variabilidad de campañas. |
| **Munir Hamad (2024)** *AutoCAD 2025* | `F:\universidad\libros_auxiliares_para_tfg\AutoCAD 2025...rar` | Referencia de dibujo técnico CAD. |

---

## 2. Otros Recursos Valiosos en `F:\universidad\Mi_TFG\`
- **Artículos científicos adicionales (`Mi_TFG\Articulos\` y `Mi_TFG\Bioetanol\`):** 12 PDFs (incluyendo Elsevier `S0016236125032569`, `S0889157525003102`, `S0961953425011365`, `S2213343725029008`, `S0255270113002560`, `fermentation-07-00025`, `develepments_in_bioethanol.pdf`) + gestor bibliográfico `library.bib`.
- **Documentos y transcripciones (`Mi_TFG\Doc\`):** `Seminario2.tex/.pdf`, `Referencias.bib` y las transcripciones de clase/tutoría `transcripcion_0.txt` y `transcripcion_1.txt` (candidatas directas a una futura pasada `INGEST` para extraer requisitos concretos del tutor!).
