# Modelos CFD 3D de `R-03` y `BF-02` para Autodesk CFD 2027

## 1. Geometrías 3D ACIS generadas y verificadas (AutoCAD 2026)

Ambas geometrías se han generado en metros (`INSUNITS = 6`) con dos sólidos estancos no solapados (`FLUID_STATIONARY` + `ROTATING_REGION`, con las cavidades exactas de ejes, rodetes, rasquetas y deflectores sustraídas para mallado puramente fluido):

| Equipo | Archivo ACIS / DWG | $D_T$ (m) | $H_L$ (80 %) | Volumen fluido neto ($\text{m}^3$) | Internos modelados |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`R-03`** | `R-03_CFD.sat` / `R-03_CFD.dwg` | 4,54 | 8,00 m | **128,57 $\text{m}^3$** | Eje central ($\varnothing\,0{,}24\text{ m}$), 2 rodetes axiales $45^\circ$ ($D_a=2{,}40\text{ m}$), 2 brazos y 2 rasquetas de pared; región rotativa $D=4{,}32\text{ m}$. |
| **`BF-02`** | `BF-02_CFD.sat` / `BF-02_CFD.dwg` | 6,32 | 11,12 m | **346,14 $\text{m}^3$** | Eje central ($\varnothing\,0{,}30\text{ m}$), 3 rodetes axiales $45^\circ$ ($D_a=2{,}53\text{ m}$), 4 deflectores verticales ($B=0{,}63\text{ m}$, holgura pared $0{,}13\text{ m}$); región rotativa $D=3{,}00\text{ m}$. |

## 2. Cómo lanzar en Autodesk CFD 2027

### Opción A — Script automático (`CFDScriptEditor.exe`)
1. Abre `D:\Autodesk_CFD\CFD 2027\CFDScriptEditor.exe` (o desde Autodesk CFD 2027: **Setup → Design Study Tools → Script Editor**).
2. Pulsa **Browse** y selecciona `setup_R03_cfd.py` (o `setup_BF02_cfd.py`), luego pulsa **Run**.
3. El script importa el `.sat`, crea el Design Study, configura el solver (`ADV 5`, turbulencia, iteraciones y capas límite) y muestra en la barra de salida los valores exactos de material y región rotativa.

### Opción B — Carga directa en la interfaz de Autodesk CFD 2027
1. **New → Browse** → selecciona `R-03_CFD.sat` (o `BF-02_CFD.sat`) y confirma unidades en **metros (m)**.
2. Crea el material **Herschel-Bulkley** y asigna:

| Parámetro | `R-03` (Presacarificación, 50 °C) | `BF-02` (SSF, 35 °C) |
| :--- | :---: | :---: |
| Densidad $\rho$ ($\text{kg/m}^3$) | 1.050 | 1.015 |
| Esfuerzo umbral $\tau_0$ ($\text{Pa}$) | 15,0 | 3,0 |
| Índice de consistencia $K$ ($\text{Pa}\cdot\text{s}^n$) | 2,0 | 0,35 |
| Índice de flujo $n$ (–) | 0,42 | 0,55 |
| Límites $\mu_{\text{mín}} / \mu_{\text{máx}}$ ($\text{Pa}\cdot\text{s}$) | $0{,}001\;/\;50$ | $0{,}001\;/\;25$ |
| Velocidad de giro `ROTATING_REGION` | **18 rpm** (eje $Z$) | **26 rpm** (eje $Z$, $v_{\text{tip}} = 3{,}44\text{ m/s}$) |
| Cara superior ($z = H_L$) | *Slip / Symmetry* | *Slip / Symmetry* |
| Modelo de turbulencia / Esquema | Laminar / `ADV 5` | `SST k-omega` / `ADV 5` |

## 3. Resultados a extraer para el Tomo I
- **Plano vertical axial ($Y=0$):** mapa de velocidad ($v$, m/s) para descartar cavernas o zonas muertas ($v < 0{,}05\text{ m/s}$).
- **Esfuerzo cortante ($\tau$, Pa) y velocidad de corte ($\dot{\gamma}$, $\text{s}^{-1}$):** confirmar bajo cizallamiento en `BF-02` para proteger *S. cerevisiae*.
- **Par en el eje ($M_z$ → $P = 2\pi N M_z$):** contrastar con $58{,}3\text{ kW}$/tanque en `R-03` ($0{,}45\text{ kW/m}^3$) y $52{,}3\text{ kW}$/tanque en `BF-02` ($0{,}15\text{ kW/m}^3$).
