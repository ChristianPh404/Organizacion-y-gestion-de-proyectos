# Reglas e Invariantes del Proyecto TFG — Biorrefinería Oleícola (Loja, Granada)

Estas reglas son **invariantes congelados** del TFG (Tomos I–V, planos, wiki y portal SCADA). Ningún capítulo, plano, tabla o script nuevo debe contradecirlos sin autorización expresa del autor.

## 1. Fuente Única de Verdad y Trazabilidad
- **Datos numéricos maestros:** `TFG/Programacion/tfg.db` (y los balances exportados al Tomo I). Nunca inventar caudales, potencias, rendimientos ni resultados de simulación (ChemCAD, Autodesk CFD, FEA).
- **Etiquetado de madurez:** Distinguir siempre entre datos `VERIFICADO` (cerrados con cálculo + fuente/norma/simulación), `PROVISIONAL` (orden de magnitud / literatura pendiente de validar en ChemCAD o CFD) y `PENDIENTE` (aún por desarrollar en Tomos II–V).
- **Regla de 2 intentos:** Si una simulación, compilación LaTeX o script CAD falla 2 veces seguidas, detener los parches automáticos y escalar la decisión técnica al autor.
- **Doble control al cerrar un Tomo:** Antes de dar por cerrado un Tomo o anexo, realizar una auditoría cruzada independiente de tags de equipos, caudales, unidades, normativa y referencias frente a `tfg.db` y Tomo I.

## 2. Invariantes de Proceso y Equipos (50 Equipos Maestros)
- **Total de equipos:** **50** (incluyendo `CTW-01` torre de refrigeración como ficha propia y el tren de depuración de humos `CY-01`, `DS-01`, `FM-01`).
- **Motores CHP a biometano:** Código oficial **`Q-02`** ($2 \times 2{,}0\;\text{MW}_e$). **Nunca usar `M-01`** (reservado para mezcladores `M-XX`).
- **Tren PSSF C6 (arquitectura segregada obligatoria):** **`R-03` → `E-03` → `BF-02`** (nunca doble consigna $50 \to 35\,^\circ\text{C}$ dentro de `BF-02`).
  - `R-03`: $2 \times 162\;\text{m}^3$ ($D=4{,}54\;\text{m}, H=9{,}99\;\text{m}$, $50\,^\circ\text{C}$, $4\;\text{h}$, $P/V=0{,}45\;\text{kW/m}^3$, **agitador helicoidal de alto par con rasquetas de pared**).
  - `E-03`: $1+1 \times 186{,}4\;\text{m}^2$ ($1.027{,}4\;\text{kW}$, $50 \to 35\,^\circ\text{C}$, **intercambiador de placas de canal ancho / espiral**, nunca carcasa y tubos; disparo SIS `TAHH-401` a $42\,^\circ\text{C}$).
  - `BF-02`: $9+1 \times 436\;\text{m}^3$ ($D=6{,}32\;\text{m}, H=13{,}90\;\text{m}$, $35\,^\circ\text{C}$, $48\;\text{h}$, $P/V=0{,}15\;\text{kW/m}^3$, $v_{\text{tip}} \le 3{,}5\;\text{m/s}$).
- **Campañas estacionales:** `B-1` (hueso de aceituna), `B-2` (hoja de olivo, gobernante en la mayoría de equipos biológicos/EDARI), `B-4` (madera de poda).

## 3. Invariantes de Implantación (Parcela Loja)
- **Parcela catastral:** `0032503VG0103C0000QR` (Polígono Industrial San Isidro, Loja, Granada), **$24.637{,}2\;\text{m}^2$** ($24.500{,}0\;\text{m}^2$ ocupados en 14 áreas, holgura $+137{,}2\;\text{m}^2$).
- **Áreas reajustadas congeladas:**
  - **Área 2 (Parque de Biomasas):** `4.400 m²` (playa de poda `2.400 m²`, apilado a `6,0 m` con protocolo anti-autoignición: sondas multipunto + IR con alarma $55\text{--}60\,^\circ\text{C}$, FIFO $<20$ días, pasillos cortafuegos `6 m`).
  - **Área 7 (Almacén Lignina / Expedición):** `3.000 m²`.
  - **Área 8 (EDARI y Biogás):** `3.300 m²` para alojar `DA-01` ($6 \times 2.455\;\text{m}^3$, $D=19{,}8\;\text{m}$, $H=8{,}0\;\text{m}$).

## 4. Invariantes Normativos y Tipográficos
- **Marco legal (Andalucía / España):** `Ley 7/2022` (residuos), `Ley 7/2007` (GICA) y `Decreto 73/2012` (Andalucía — nunca citar normativa autonómica de otra CCAA), `RD 656/2017` (APQ), `RD 809/2021` (REP / ITC EP-01), `RD 1042/2017` (emisiones combustión mediana), `RD 1627/1997` (ESS), `Reglamento (UE) 2016/425` (EPIs).
- **LaTeX en español:** Usar siempre `\text{máx}`, `\text{mín}`, `\text{lím}`, `\text{adm}` (nunca `\max`, `\min`, `\lim`), coma decimal en prosa/tablas y enlaces verificados.
- **Autodesk CFD (Windows ES):** Introducir siempre **coma decimal** (`,`) en el Material Editor (p. ej. `0,42`, nunca `0.42`).
