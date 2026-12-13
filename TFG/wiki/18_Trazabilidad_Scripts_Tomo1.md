---
tipo: trazabilidad_interna
area: tomo1_calculo
estado: activo
actualizado: 2026-12-13
---

# 18. Trazabilidad Interna: Scripts de Cálculo vs. Tomo I (Documento Entregable)

> **Propósito:** Mantener la trazabilidad completa entre los archivos de programación (`.py`, `.db`, `.dwg`) y las tablas/ecuaciones de la memoria entregable (`TOMO1/tomo1_memoria.pdf`), evitando incluir nombres de scripts internos en el texto académico oficial.
>
> **Copia de trabajo con referencias explícitas a scripts:** [capitulo7_balances.tex](file:///F:/universidad/4º/proyectos/Organizacion%20y%20gestion%20de%20proyectos/TFG/TOMO1/capitulo7_balances.tex) (se conserva intacta como referencia de auditoría).

---

## 1. Mapa de Origen de Datos del Tomo I

| Sección de `tomo1_memoria.pdf` | Contenido en la Memoria Entregable | Archivo(s) Fuente Internos |
| :--- | :--- | :--- |
| **Cap. 3 (Tamaño y Mercado)** | Series MAPA/AICA, precios, escenarios `B-1..B-5*`, `15.672 t/año` | `Estudio_de_Mercado/estudio_mercado2.tex` |
| **Cap. 4 (Localización)** | Matrices ponderadas, Brown–Gibson, sensibilidad, INE/EPA | `Localizacion/estudio_localizacion.tex` |
| **Cap. 5.2 (Diagrama de Bloques)** | Figura 5.1 vectorial en página A3 apaisada | `TOMO1/figuras/diagrama_bloques_tikz.tex` (basado en `F:\universidad\4º\proyectos\plano\Diagrama_de_bloques.pdf` y `Planos_DWG/Fatima.dwg`) |
| **Cap. 5.3 (Tablas 5.2, 5.3, 5.4)** | Balances globales `B-1`, `B-2`, `B-4`, corrientes clave y demandas térmicas | `F:\universidad\TFG\Programacion\diseno_equipos.py` (`calcular_red_corrientes_campana`, `dimensionar_equipos_campana`) |
| **Cap. 5.5 (Implantación SLP)** | 14 áreas (`24.500 m²`), matriz y diagrama triangular | `Implantacion/estudio_implantacion.tex` + `TOMO1/figuras/diagrama_triangular_14_actividades.pdf` |
| **Anexo 7.1 (Balances por Unidad)** | 32 unidades, balances de materia/energía y tabla maestra de corrientes | `TOMO1/anexo7_1_balances.tex` (generado originalmente por `TOMO1/generar_capitulo7_tex.py` sobre `tfg.db`) |
| **Anexo 7.2 (Diseño de Equipos)** | Envolvente multicampaña (18 equipos), ecuaciones de diseño, ASME VIII, agitación y hojas de especificaciones | `F:\universidad\TFG\Programacion\diseno_equipos.py` + `F:\universidad\TFG\Programacion\cinetica_y_destilacion.py` + `wiki/17_Parametros_Ecuaciones_Simulacion_Literatura.md` |

---

## 2. Notas Técnicas de Revisión Pendiente en Scripts `.py`

1. **Agitación en `BF-01` y `BF-02` (`diseno_equipos.py`, línea 955):**
   - El script asigna actualmente `0,45 kW/m³` a `R-03`, `BF-01` y `BF-02`. En el Anexo 7.2 se ha dejado documentado que, aunque `0,45 kW/m³` es adecuado para la pasta celulósica de `R-03`, en los fermentadores anaerobios `BF-01` y `BF-02` la potencia real de agitación con impulsores axiales (*Hydrofoil*) se sitúa en `0,05–0,15 kW/m³` (`Doran, 2013`). Conviene actualizar ese coeficiente en `diseno_equipos.py` antes del cálculo definitivo del presupuesto eléctrico (Tomo IV).
2. **Modelo de reactores biológicos (`cinetica_y_destilacion.py` y `generar_capitulo7_tex.py`):**
   - En el Tomo I entregable se han eliminado las referencias a `PFR` / flujo pistón en los biorreactores (`R-03`, `BF-01`, `BF-02`), formulándolos correctamente como **baterías de tanques agitados en lote/semilote escalonado (*batch* / *fed-batch*)**.
3. **Verificación futura en ChemCAD:**
   - Las columnas `Z-01` y `Z-02`, el tambor `V-101`, los enfriadores (`E-03`, `E-04`, `E-06`) y el *water scrubbing* (`A-02A/B`) se contrastarán en ChemCAD (`NRTL`/`SRK`) según la estrategia de [16_Futuras_Mejoras_y_Feedback_Docente.md](16_Futuras_Mejoras_y_Feedback_Docente.md).


---

## 3. Sincronización de Inventario Completo (`44 Equipos`), `MPRE` (AutoCAD) y SCADA 3D

- **Base SQLite (`F:\universidad\TFG\Programacion\tfg.db`):** actualizada mediante `diseno_equipos.py` y consultable en tablas interactivas con `ver_calculos_tfg.py` (30 equipos de proceso + 14 silos/depósitos `SL-01..06`, `TK-01..08`; composiciones másicas y molares en `composicion_detallada_corrientes`, balances por especie en `balance_componentes_equipos` e interfaz `interfaz_chemcad_corrientes`).
- **Plano AutoCAD (`Planos_DWG/Fatima.dwg`, pestaña `MPRE`):**
  - Rombos límite de batería sustituidos por silos/depósitos con **tags nativos en atributos de bloque** y sus equipos de transporte (`CT-01A/B/C`, `P-01`, `P-08`, `P-27..P-32`, `J-03..J-05`).
  - Tabla `Equipos` depurada al estilo de `Flujo` por familias (`SL-XX`, `TK-XX`, 31 filas) y capas reducidas a 5 capas activas en `MPRE` (24 totales tras `PurgeAll`).
  - **Pendiente para paso final a PFD / P&ID:**
    1. Sustituir la tabla de corrientes actual de `MPRE` (cruces `x`) por la tabla cuantitativa con **flujos másicos por componente (`kg/h`), caudal total, presión, temperatura y fase/estado (`S`, `L`, `G`, `S+L`)** extraída de `tfg.db` / ChemCAD.
    2. Afinar la simbología geométrica específica de cada depósito según su contenido (silos **cónicos** de descarga por gravedad para sólidos `SL-01..06` y `TK-04`, **bala presurizada** para `TK-02` $\text{NH}_3$ a 10 bar, y **cilíndricos verticales** con pantalla flotante/cubeto APQ para líquidos `TK-01`, `TK-03A/B`, `TK-05..08`).
- **SCADA 3D (`TFG/SCADA_Biorrefineria/index.html`):** sincronizado con los **44 equipos**, cantidades exactas ($n_{\text{op}} + n_{\text{res}}$), volúmenes envolventes, potencias optimizadas (`BF-01`/`BF-02`) y conexiones actualizadas (incluyendo `Z-02`, `CF-01`, `CF-02`, `TK-01..08`, `SL-01..06`).
