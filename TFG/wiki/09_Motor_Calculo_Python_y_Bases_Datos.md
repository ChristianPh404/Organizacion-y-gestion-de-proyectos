---
tipo: calculo
area: proceso
estado: activo
actualizado: 2026-11-29
fuentes: ["F:\\universidad\\TFG\\Programacion\\Memoria_Calculo.md"]
---

# 09 — Motor de Cálculo en Python y Bases de Datos (`TFG\Programacion`)

[⬅ Biblioteca y Fuentes Externas](08_Biblioteca_y_Fuentes_Externas.md) | [Índice (`index.md`)](index.md) | [Segundo Cerebro](00_INDICE_SEGUNDO_CEREBRO.md)

En `F:\universidad\TFG\Programacion\` ya dispones de una suite propia de ingeniería en Python + SQLite para el **dimensionamiento riguroso de tuberías (líquidos, vapor y gases) y selección de bombas**, lista para reutilizar en la fase de dimensionamiento de líneas del PFD y P&ID de la biorrefinería.

---

## 1. Inventario de Módulos y Bases de Datos

| Archivo (`F:\universidad\TFG\Programacion\`) | Función Técnica | Uso Directo en el TFG |
| :--- | :--- | :--- |
| `Calculo.py` | Orquestador de dimensionamiento (`dimensionar_tuberia_vapor`) con solver raíz **Brent** (`scipy.optimize.brentq`), ajuste a diámetro comercial, control de velocidad máxima y bucle iterativo de $P_2$ real (convergencia $< 10\text{ Pa}$). | Dimensionar todas las líneas de **vapor HP ($25\text{ bar}$) y LP ($2,5\text{--}3\text{ bar}$)** desde `Q-01` a `R-01` y `E-05`, así como la línea de **biogás/biometano** (`DA-01` $\to$ `A-02` $\to$ `Q-01`) con el modelo isotérmico compresible. |
| `Vapor.py` + `vapor_recalentado_data.py` + `vapor.db` | Interpolación termodinámica analítica con `scipy.interpolate`: 1D (`interp1d`) para vapor saturado y 2D Delaunay (`LinearNDInterpolator`) para vapor recalentado. | Propiedades exactas de vapor de proceso sin error de discretización. |
| `Tuberias.py` + `tuberias.db` | Catálogo de diámetros interiores comerciales por `DN` y `Schedule` + longitudes equivalentes de accesorios. | Selección normalizada de tuberías para la lista de líneas del P&ID (`P&D`). |
| `digitalizacion_bombas.py` + `modelo_bomba.py` + `bombas/` | Digitalización de curvas características ($H\text{--}Q$, $P\text{--}Q$, $\text{NPSH}_r$) desde catálogos (`bombas.db`, `bombas_catalogo.json`, `curvas_bombas.csv`). | Selección de bombas centrífugas de trasiego (`P-01..P-25`) y verificación de cavitación ($\text{NPSH}_d > \text{NPSH}_r$) en corrientes calientes (p. ej. fondos de `Z-01`, condensado de `TKR-01` y salida de `E-04`). |
| `unificar_bases_datos.py` + `tfg.db` | Unificación en base de datos SQLite única (`tfg.db`) con registro de auditoría de cálculos. | Trazabilidad reproducible para el anexo de cálculos mecánicos e hidráulicos de la memoria. |
| `Memoria_Calculo.md` | Documentación matemática detallada (Darcy-Weisbach, flujo compresible isotérmico y logs con error $10^{-26}\text{--}10^{-29}$). | Base directa para redactar el apartado de metodología hidráulica en LaTeX. |

---

## 2. Integración Recomendada con el Segundo Cerebro y Graphify
- Este directorio (`23` archivos Python, SQLite, CSV, JSON e imágenes de curvas) es el **candidato nº 1 para indexar con `Graphify`** (análisis AST determinista con `tree-sitter`) junto con `TFG/wiki/`, de modo que cualquier agente pueda consultar en segundos qué función de `Calculo.py` o qué tabla de `tfg.db` usar al dimensionar cada línea del P&ID.
