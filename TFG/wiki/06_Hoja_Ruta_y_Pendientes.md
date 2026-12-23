# 06 — Hoja de Ruta Global, Entregables Cerrados y Tareas Pendientes

[⬅ SCADA 3D y Bibliografía](05_SCADA_3D_y_Bibliografia.md) | [Índice del Segundo Cerebro](00_INDICE_SEGUNDO_CEREBRO.md)

---

## 1. Semáforo de Estado de los Entregables del TFG

| Documento / Bloque del TFG | Archivo Principal | Estado Actual | Notas Clave |
| :--- | :--- | :---: | :--- |
| **1. Estudio de Mercado y Capacidad** | [estudio_mercado2.pdf](../Estudio_de_Mercado/estudio_mercado2.pdf) | **CERRADO / AUDITADO** | $120.000\text{ t b.s./año}$ (`B-5*`), modelos Jackson-Black y Massey-Black verificados al 100 %. |
| **2. Estudio de Localización** | [estudio_localizacion.pdf](../Localizacion/estudio_localizacion.pdf) | **CERRADO / AUDITADO** | P.I. San Isidro (Loja), parcela `0032503VG0103C0000QR` ($24.637,2\text{ m}^2$), Brown-Gibson y planos A3/A4. |
| **3. Estudio de Implantación (SLP)** | [estudio_implantacion.pdf](../Implantacion/estudio_implantacion.pdf) | **CERRADO / ACTUALIZADO** | 13 actividades ($24.500\text{ m}^2$), Matriz SLP, Diagramas IA/IE y Plano de Implantación sincronizado sin menciones a `.dwg`. |
| **4. Diagrama de Cajas (`D_bloques`)** | Pestaña `D_bloques` (CAD) | **ACTUALIZADO** | Sin intercambiadores de calor (nivel conceptual de bloques), con lavado de agua desmineralizada en `F-01`, `A-01` previo a neutralización con $\text{NH}_3$, líneas C5/C6 separadas y `CF-01` previo a `Z-01`. |
| **5. Diagrama Simbólico Base (`mpre`)** | Pestaña `mpre` (CAD) | **ACTUALIZADO** | Incorpora las 9 acciones técnicas (`E-04`, agua lavado `F-01`, `A-01` previo a $\text{NH}_3$, `BF-01`/`BF-02` + salto térmico $50\to35\,{}^{\circ}\text{C}$, `CF-01` pre-`Z-01`, hervidor `E-05`, zeolitas `A-03A/B`, cierre `DA-01`/`Q-01`). |
| **6. PFD Definitivo y P&ID Completo** | Derivados desde `mpre` | **SIGUIENTE FASE** | Añadir tabla de corrientes numeradas (PFD) y lazos completos ISA-5.1 + válvulas de bloqueo/control/seguridad (P&ID). |
| **7. Dimensionamiento Mecánico y Costes** | Cálculos equipos / ChemCAD | **EN PROGRESO** | Recipientes a presión, reactores `R-01`/`R-02`/`BF-01`/`BF-02`, columna `Z-01`, intercambiadores `E-04`/`E-05`. |
| **8. Evaluación Económica Final (VAN/TIR)** | Memoria económica TFG | **PENDIENTE** | Integrar CAPEX + OPEX detallados con los ingresos auditados ($\$30,66\text{ M/año} \approx 28,13\text{ M€/año}$). |

---

## 2. Checklist Accionable de Próximos Pasos (De `mpre` a PFD y P&ID)

### Paso A — Al pasar de `mpre` al Diagrama de Flujo de Proceso (PFD)
- [ ] Numerar correlativamente todas las corrientes principales con rombos/banderas según `UNE-EN ISO 10628-1` y vincularlas a la tabla de balance de materia y energía ($15,00\text{ t b.s./h}$ y envolventes $Q_{\text{máx}}$).
- [ ] Indicar sobre los equipos principales sus condiciones nominales de diseño ($T$, $P$, material y servicio térmico: vapor HP $25\text{ bar}$, vapor LP $2,5\text{--}3\text{ bar}$, agua refrigeración $25\,{}^{\circ}\text{C}$).
- [ ] Verificar que la recirculación de etanol/agua del ciclo Organosolv (`D-01` $\to$ `M-01` $\to$ `R-02`) cierre el balance de disolvente.

### Paso B — Al pasar del PFD al Diagrama de Tuberías e Instrumentación (P&ID)
- [ ] Trazar los **lazos de control obligatorios ISA-5.1** documentados en [03_Ingenieria_Proceso_y_Balances.md](03_Ingenieria_Proceso_y_Balances.md):
  - `TIC-101 / TCV-101` en camisa de vapor de `R-01` ($128\,{}^{\circ}\text{C}$).
  - `TIC-104 / TCV-104` en salida de *slurry* de `E-04` ($50\,{}^{\circ}\text{C}$).
  - `PDI-101` en filtro prensa `F-01` y secuencia de agua desmineralizada de lavado ($2:1$).
  - `FI-101` en columnas `A-01` **aguas arriba** del tanque de neutralización con $\text{NH}_3$ (`pHIC`).
  - `TIC-201` y `pHIC-201` en `BF-01` ($37\,{}^{\circ}\text{C}$, $96\text{ h}$).
  - `TIC-202` de doble consigna ($50\,{}^{\circ}\text{C} \to 35\,{}^{\circ}\text{C}$) en `BF-02`.
  - `SC-301` en decanter `CF-01` **aguas arriba** de `Z-01`.
  - `PIC-401` (cabeza), `LIC-401` (fondos) y `TIC-401 / TCV-405` (vapor a hervidor `E-05`) en columna `Z-01`.
  - Válvulas secuenciales automáticas en tamices moleculares `A-03A/B` (PSA zeolita 3A).
  - `TIC-501`, `PIC-501` y analizador `AI` ($\text{CH}_4/\text{CO}_2$) en digestor `DA-01` + sistema `BMS` en caldera `Q-01`.
- [ ] Añadir válvulas de seguridad por sobrepresión (`PSV`) en equipos presurizados (`R-01`, `R-02`, `V-101`, `A-03A/B`, `Q-01`) y bombas centrífugas/tornillo duplicadas (`A/B` en *stand-by*) en puntos críticos de trasiego de *slurry*.
- [ ] Completar el DNI real en la línea de firma de la *Declaración de Uso de IA Generativa* antes de generar el PDF definitivo de entrega en PRADO.

---

## 3. Feedback Docente OGP, TODO / Revisiones y Futuras Implementaciones
- Consultar [20_TODO_Revisiones_y_Guia_5_Tomos.md](20_TODO_Revisiones_y_Guia_5_Tomos.md) (**TODO/revisiones abiertas**, qué aprovechar de `Proyecto biomasa/` y `BAT Villarino` para los 5 Tomos, normativa andaluza y EsIA guía en Andalucía).
- Consultar la ficha específica [16_Futuras_Mejoras_y_Feedback_Docente.md](16_Futuras_Mejoras_y_Feedback_Docente.md) (comentarios oficiales de Mercado, Localización e Implantación, mejoras de planos Tomo II y skills opcionales de defensa/revisión final).
