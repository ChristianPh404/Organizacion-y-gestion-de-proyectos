---
tipo: articulo_cientifico
id: ART_08
autores: ["I.I.K. Veloso", "V.T. Mazziero", "D.A. Lemos", "A.J.G. Cruz", "M.O. Cerri", "A.C. Badino"]
anio: 2026
equipos_tfg: ["BF-02", "E-03", "SC-01", "Z-01"]
pdf_original: "F:\\universidad\\4º\\proyectos\\Organizacion y gestion de proyectos\\TFG\\Articulos\\Model-based optimization of stripping onset in Saccharomyces cerevisiae very-high-gravity ethanol fermentations.pdf"
---

# Optimización basada en modelo del instante de inicio del *stripping* en fermentaciones alcohólicas de muy alta gravedad con *Saccharomyces cerevisiae* (Veloso et al., 2026)

## 1. Ficha Bibliográfica

- **Título original:** *Model-based optimization of stripping onset in Saccharomyces cerevisiae very-high-gravity ethanol fermentations*
- **Autores:** I.I.K. Veloso, V.T. Mazziero, D.A. Lemos, A.J.G. Cruz, M.O. Cerri, A.C. Badino
- **Año:** 2026 *(disponible en línea desde el 27 de diciembre de 2025)*
- **Revista:** *Biochemical Engineering Journal*, Vol. 227 (2026), 110057
- **DOI:** `https://doi.org/10.1016/j.bej.2025.110057`
- **Ruta del PDF local:** `F:\universidad\4º\proyectos\Organizacion y gestion de proyectos\TFG\Articulos\Model-based optimization of stripping onset in Saccharomyces cerevisiae very-high-gravity ethanol fermentations.pdf`

---

## 2. Resumen Técnico en Español

El artículo aborda la intensificación de la fermentación etanólica en condiciones de muy alta gravedad (VHG, *very-high-gravity*, con concentraciones de azúcar en alimentación `≥ 250 g/L`, aquí `~432–435 g/L` de sacarosa) mediante fermentación extractiva en lote alimentado (*fed-batch*) acoplada a eliminación *in situ* de etanol por arrastre con `CO₂` endógeno (*gas stripping*). El objetivo central es cuantificar el efecto acoplado de la temperatura (`28–34 °C`) y del instante de inicio del *stripping* ($t_s$, o umbral de concentración de etanol $C_E^*$) sobre la productividad volumétrica de etanol ($P_{CE}$), resolviendo la fuerte colinealidad entre parámetros cinéticos y la sinergia térmica de la toxicidad por etanol en *Saccharomyces cerevisiae* (cepa industrial Y-904, alta densidad celular inicial `100 g/L`).

Para ello, los autores formulan un modelo mecanístico intrínseco que corrige el volumen abiótico disponible debido a la fracción volumétrica celular ($\rho_X = 390\ \text{g/L}$) e incluye el reparto intracelular/extracelular de etanol ($\gamma = 0{,}78$), cinética Monod extendida con inhibición por sustrato, etanol y biomasa, variación dinámica de volumen líquido y correlaciones lineales de transferencia de materia para etanol ($k_E$) y agua ($k_W$) dependientes de la temperatura y del caudal específico de gas ($\phi_G$). La calibración de parámetros sobre ensayos convencionales (`28–34 °C`) se ejecutó en Python (`SciPy v1.16.0`) mediante descenso de coordenadas por bloques aleatorizado con regularización de Tikhonov (`RBCD-TR`) y evolución diferencial, validando posteriormente el modelo frente a fermentaciones extractivas VHG en biorreactor de columna de burbujeo de `2 L` (`FG = 5 L/min` de `CO₂`). Finalmente, se optimizó una trayectoria dinámica de temperatura acoplada a $t_s$ mediante colocación directa en **CasADi + IPOPT** frente a evolución diferencial.

Los resultados demuestran que iniciar el *stripping* desde $t_s = 0\ \text{h}$ penaliza la productividad volumétrica, especialmente a bajas temperaturas, debido a la evaporación preferencial de agua que concentra el medio y agrava la inhibición posterior. El análisis de meseta de productividad (`±0,5 %` respecto al máximo $P_{CE,\max}$) permitió retrasar el umbral óptimo de inicio ($C_{E,\text{opt}}^*$) hasta `59 g/L` a `28 °C` ($t_s = 4\ \text{h}$) y `36 g/L` a `34 °C` ($t_s = 1{,}6\ \text{h}$), logrando un ahorro medio de gas equivalente a `1,05 ± 0,06 h` por ciclo sin pérdida significativa de rendimiento (título total equivalente `~140 g/L` ≈ `18 °GL`). La optimización de trayectoria térmica con CasADi (arranque a `34 °C` hasta las `6 h`, enfriamiento progresivo hasta `30,3 °C` a las `10 h` y $t_s = 1{,}20\ \text{h}$) predice una productividad de `12,32 ± 0,35 g L⁻¹ h⁻¹` en `11,8 h` (`15,1 °GL` equivalentes), superando entre un `40 %` y un `70 %` los estándares industriales convencionales (`7–9 g L⁻¹ h⁻¹`).

---

## 3. Datos Cuantitativos Extraídos Relevantes para el TFG

### 3.1. Modelo cinético Monod extendido, transferencia de materia y parámetros calibrados (Sec. 2.5 y Tabla 2)

Ecuación cinética de velocidad específica de crecimiento ($\mu$, Ec. 11) y coeficientes de transferencia gas-líquido (Ecs. 7–8, Campos et al., 2022):
- $\mu = \mu_{\max} \cdot \dfrac{S}{K_S + S + S^2 / K_{IS}} \cdot \left(1 - \dfrac{C_E}{C_{E,\max}}\right)^n \cdot \left(1 - \dfrac{C_X}{C_{X,\max}}\right)^m$
- $k_E = 2{,}715 \times 10^{-2}\,\phi_G + 4{,}107 \times 10^{-3}\,T - 1{,}317 \times 10^{-1}\ [\text{h}^{-1}]$
- $k_W = 2{,}872 \times 10^{-3}\,\phi_G + 1{,}928 \times 10^{-5}\,T - 8{,}058 \times 10^{-5}\ [\text{h}^{-1}]$

| Parámetro | Expresión / Valor validado ($T \in [28, 34]\ ^\circ\text{C}$) | Unidades | Valor a 28 °C → 34 °C / Notas |
| :--- | :--- | :---: | :--- |
| $\mu_{\max}$ | `(0,206 ± 0,019) + (0,0257 ± 0,002) · (T - 28)` | `h⁻¹` | `0,206` → `0,360 h⁻¹` |
| $K_S$ | `(22,275 ± 4,106) + (0,235 ± 0,017) · (T - 28)` | `g L⁻¹` | `22,275` → `23,685 g L⁻¹` (régimen alto azúcar) |
| $K_{IS}$ | `(182,322 ± 9,151) - (0,437 ± 0,021) · (T - 28)` | `g L⁻¹` | `182` → `179 g L⁻¹` |
| $C_{E,\max}$ | `(124,366 ± 2,043) - (3,552 ± 0,172) · (T - 28)` | `g L⁻¹` | `124,37` (`15,8 % v/v`) → `103,05 g L⁻¹` (`13,1 % v/v`); a 30 °C: `117,3` |
| $n$ (exponente inhib. etanol) | `0,709 ± 0,036` | `—` | Independiente de $T$ |
| $m$ (exponente inhib. biomasa) | `3,584 ± 0,363` | `—` | Independiente de $T$ |
| $C_{X,\max}$ (fijo) | `320` | `g L⁻¹` | Capacidad máxima de carga del sistema |
| $Y_{X/S}$ / $Y_{P/S}$ (fijos) | `0,0393` / `0,466` | `g g⁻¹` | ~`4 %` conversión a biomasa; ~`91 %` rendimiento teórico etanol |
| $\rho_X$ / $\gamma$ | `390 g L⁻¹` / `0,78` | `g L⁻¹` / `—` | Densidad seca celular / coeficiente partición etanol intra-extracelular |
| Ajuste y validación | Ajuste CF: $R^2 = 0{,}981$; Validación EF-VHG: $R^2 = 0{,}9834 \pm 0{,}0002$ | `—` | `RMSE = 3,938 ± 0,027`; `MAPE = 7,831 ± 0,168 %` |

### 3.2. Resultados experimentales de fermentación convencional (`CF`) vs. extractiva VHG (`EF-VHG`) (Tabla 3 y Sec. 3.2–3.4)

| Ensayo | $T$ (°C) | $F_{\text{feed}}$ (L h⁻¹) | $C_{S,\text{feed}}$ (g L⁻¹) | $C_{E,\text{opt}}^*$ (g L⁻¹) | $t_s$ (h) | $t_f$ (h) | $P_{CE}$ (g L⁻¹ h⁻¹) | $C_E(t_f)$ caldo (g L⁻¹) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **CF28** | `28` | `0,280` (5 h) | `295,0` | `—` | `—` | `9,15` | `10,15` | `99,55` |
| **CF30** | `30` | `0,280` (5 h) | `296,8` | `—` | `—` | `8,00` | `10,69` | `96,21` |
| **CF32** | `32` | `0,280` (5 h) | `296,0` | `—` | `—` | `7,15` | `12,30` | `98,87` |
| **CF34** | `34` | `0,280` (5 h) | `296,4` | `—` | `—` | `7,20` | `12,26` | `95,87` |
| **EF-VHG28** | `28` | `0,175` (8 h) | `432,0` | `59` | `4,0` | `14,8` | `9,60` | `108,37` (`13,7 °GL`) |
| **EF-VHG30** | `30` | `0,175` (8 h) | `434,6` | `54` *(55 en Fig. 2b)* | `3,0` | `13,4` | `10,67` | `106,15` |
| **EF-VHG32** | `32` | `0,175` (8 h) | `434,3` | `49` *(46 en Fig. 2b)* | `2,0` | `12,2` | `11,71` | `101,78` |
| **EF-VHG34** | `34` | `0,175` (8 h) | `431,6` | `36` | `1,6` | `12,1` | `11,73` | `91,12` (`11,5 °GL`) |
| **Perfil T óptimo (CasADi)** | `34 → 30,3` | `0,175` (8 h) | VHG | `—` | `1,20 ± 0,22` | `11,8 ± 0,31` | `12,32 ± 0,35` | $C_{E,\text{total}} = 119{,}5 \pm 3{,}4$ (`15,1 °GL`) |

*(Condiciones comunes: biorreactor columna de burbujeo `2 L`, `D = 9,2 cm`, `H = 47,7 cm`, $C_{X0} = 100\ \text{g/L}$, `pH 4,6`, en EF-VHG caudal `CO₂ = 5 L/min`, duración media de stripping `11,1 h`, etanol total producido en EF-VHG ~`140 g/L` ≈ `18 °GL`; ahorro medio de gas por criterio de meseta `±0,5 %` = `1,05 ± 0,06 h/ciclo`; máximo global simulado sin tolerancia: $P_{CE,\max} = 10{,}92\ \text{g L}^{-1}\text{h}^{-1}$ a `33,3 °C` y $C_E^* = 25\ \text{g/L}$).*

---

## 4. Aplicación Directa en Nuestro TFG

- **Parámetros cinéticos dependientes de temperatura para el biorreactor PSSF `BF-02` (Python / Anexo 7.2):** Suministra un juego completo, coherente y validado estadísticamente ($R^2 > 0{,}98$) de ecuaciones Monod extendidas para *S. cerevisiae* en el intervalo `28–34 °C` (ampliable con precaución hasta `35 °C`, consigna de nuestro PSSF), permitiendo modelar en Python (`scipy.integrate.solve_ivp`) la caída real de $C_{E,\max}$ con la temperatura (`124,4 → 103,1 g/L` entre `28` y `34 °C`) y la inhibición combinada por sustrato ($K_{IS} \approx 180\ \text{g/L}$), producto ($n = 0{,}709$) y biomasa ($m = 3{,}584$).
- **Justificación del control térmico estricto en `BF-02` (`E-03` y lazo `TIC-202`):** Demuestra cuantitativamente que operar a temperaturas elevadas sin control o enfriamiento progresivo desploma la tolerancia al etanol de la levadura, respaldando el lazo `TIC-202` sobre la camisa del fermentador y el enfriador `E-03` (`50 → 35 °C`) tras la presacarificación en `R-03`, e incluso proponiendo como línea de mejora avanzada un perfil dinámico decreciente de temperatura (`34 → 30,3 °C`).
- **Argumentación técnica para el *scrubber* `SC-01` y futura intensificación VHG (Tomo I — Futuras Mejoras / Destilación `Z-01`):**
  - El artículo evidencia que un incremento del título alcohólico en caldo (pasando de `8–10 °GL` convencionales hacia `11,5–15,1 °GL`) reduce drásticamente el consumo específico de vapor en la columna rectificadora `Z-01` y el volumen de vinazas hacia el digestor `DA-01`.
  - Si en futuras ampliaciones de la planta se implantase fermentación extractiva con recirculación de `CO₂` en `BF-02`, el criterio de meseta de Veloso et al. (`±0,5 %` de $P_{CE,\max}$, inicio diferido a `36–59 g/L` de etanol según $T$) define la lógica de control óptima para minimizar el consumo eléctrico de compresión y el arrastre innecesario de agua hacia `SC-01`.
