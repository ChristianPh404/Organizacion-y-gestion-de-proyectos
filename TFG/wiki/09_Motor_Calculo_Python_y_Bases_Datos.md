---
tipo: calculo
area: proceso
estado: activo
actualizado: 2026-12-28
fuentes:
  - "F:\\universidad\\TFG\\Programacion\\Calculo.py"
  - "F:\\universidad\\TFG\\Programacion\\Calculo_tuberias_y_bombas.py"
  - "F:\\universidad\\TFG\\Programacion\\transport_selector.py"
  - "F:\\universidad\\TFG\\Programacion\\Memoria_Calculo.md"
---

# 09 — Motor de Cálculo en Python y Bases de Datos (`TFG\Programacion`)

[⬅ Biblioteca y Fuentes Externas](08_Biblioteca_y_Fuentes_Externas.md) | [Índice (`index.md`)](index.md) | [Segundo Cerebro](00_INDICE_SEGUNDO_CEREBRO.md)

En `F:\universidad\TFG\Programacion\` dispones de la suite completa de ingeniería en Python + SQLite para el **dimensionamiento riguroso de tuberías (líquidos, slurries, vapor y gases compresibles), selección de bombas KSB y diseño de equipos**, conectada a la base maestra `tfg.db`.

---

## 1. Inventario Actualizado de Módulos y Bases de Datos

| Archivo (`F:\universidad\TFG\Programacion\`) | Función Técnica | Uso Directo en el TFG |
| :--- | :--- | :--- |
| `Calculo.py` | Orquestador hidráulico (`dimensionar_tuberia_vapor`) con solver raíz **Brent** (`scipy.optimize.brentq`), ajuste a diámetro comercial, control de velocidad máxima y **cuatro regímenes**: `vapor_saturado`, `vapor_recalentado`, `gas` (isotermo con término de aceleración $2\ln(P_1/P_2)$ y límite sónico $Ma < 1/\sqrt{\gamma}$), `gas_no_isotermo` (`integrar_gas_no_isotermo` mediante EDOs acopladas `RK45` con $U_{\text{ext}}$, $\mu_{JT}$ y bloqueo sónico $Ma \to 1$) y `gas_auto` (selector físico `seleccionar_modelo_gas`). Incluye además `calcular_linea_gas_por_tramos` para cortar la línea en válvulas reguladoras con expansión isoentálpica. | Dimensionar líneas de **vapor HP (25 bar) y LP (3 bar)** desde `Q-01`, **biogás** (`DA-01 → K-01`), **biometano** (`A-02A/B → Q-02`) y **venteos $\text{CO}_2$** (`BF-01/02 → SC-01`). |
| `Calculo_tuberias_y_bombas.py` | Punto de entrada unificado: une `Calculo.py`, `transport_selector.py` y pre-selección de bombas KSB sobre las **6 familias digitalizadas** (`catalogo_campos_ksb.json`, **167 modelos**: Etanorm-RSY 960/1450, Etabloc 960/1450/2900 y Etanorm V 1450 rpm). | Cálculo integrado del **Anexo 7.4** (Tuberías, Bombas, Compresores y Transporte de Sólidos). |
| `transport_selector.py` | Selector automático bomba centrífuga / desplazamiento positivo / tornillo sin fin y pérdida de carga en *slurries* y fluidos no newtonianos (Herschel–Bulkley / Power-Law). | Corrientes pastosas y fibrosas (`C-07A`, `C-14`, `C-39a`, `C-39b`, lodos `DA-01`). |
| `Vapor.py` + `vapor_recalentado_data.py` + `vapor.db` | Interpolación termodinámica analítica (`interp1d` 1D saturado y `LinearNDInterpolator` 2D recalentado). | Propiedades exactas del vapor de proceso. |
| `Tuberias.py` + `tuberias.db` | Catálogo de diámetros interiores comerciales (`DN` y `Schedule`) y longitudes equivalentes de accesorios (`MAP_ACCESORIOS`). | Selección normalizada de tuberías para la lista de líneas del P&ID. |
| `digitalizacion_bombas.py` + `modelo_bomba.py` | Curvas características detalladas ($H\text{--}Q$, $P\text{--}Q$, $\text{NPSH}_r$) y verificación de cavitación ($\text{NPSH}_d > \text{NPSH}_r + 0{,}5\text{ m}$). | Selección definitiva de bombas (`P-01..P-30`). |
| `diseno_equipos.py` + `cinetica_y_destilacion.py` + `modelo_am2_digestor.py` + `tfg.db` | Balances multicampaña (`B-1`, `B-2`, `B-4`), dimensionamiento de los 50 equipos, cinética y modelo dinámico AM2 de `DA-01`. | Fuente única de verdad numérica del **Tomo I**. |

---

## 2. Criterio Físico de Selección de Modelo en Tuberías de Gas (`seleccionar_modelo_gas`)

Para evitar errores de hipótesis en gases compresibles (*Perry* Cap. 6, *Crane TP-410*, *Shapiro*), `Calculo.py` aplica el siguiente criterio:
1. **Flujo isotermo (`tipo_fluido="gas"`):** válido únicamente cuando se cumplen simultáneamente:
   * Tubería **sin aislar** o **enterrada** (el entorno compensa el enfriamiento por expansión).
   * Temperatura cercana a la ambiente ($|T - T_{\text{amb}}| \le 15\text{ K}$).
   * Relación longitud/diámetro grande ($L/D \ge 500$ al aire, o $L/D \ge 200$ enterrada).
   * Presión baja/moderada ($P_1 \le 5\text{ bar abs}$, $Z \approx 1$), verificando $Ma < 1/\sqrt{\gamma}$.
2. **Flujo no isotermo / adiabático (`tipo_fluido="gas_no_isotermo"`):** obligatorio cuando la tubería está **aislada** ($U_{\text{ext}} \approx 0 \to$ Fanno adiabático), es **corta** ($L/D$ bajo), opera lejos de $T_{\text{amb}}$ (vapor, humos, descarga de compresor) o a alta presión.
3. **Tramos hasta válvulas (`calcular_linea_gas_por_tramos`):** las válvulas reguladoras/reductoras rompen el tramo de tubería porque la expansión en la válvula es instantánea y sin intercambio térmico (**estrangulamiento isoentálpico**, $\Delta T = -\mu_{JT}\,\Delta P$), reanudando el cálculo en el tramo siguiente con las nuevas $(P, T)$.
