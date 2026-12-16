---
tipo: articulo_cientifico
id: ART_04
autores: ["Wooley, Robert J.", "Putsche, Victoria L."]
anio: 1996
equipos_tfg: ["R-01", "R-02", "R-03", "BF-01", "BF-02", "Z-01", "Z-02", "DA-01", "M-01"]
pdf_original: "F:\\universidad\\4º\\proyectos\\Organizacion y gestion de proyectos\\TFG\\Articulos\\Development of an ASPEN PLUS Physical Property Database for Biofuels Components  Wooley, R. J., & Putsche, V. L. (1996).pdf"
---

# Desarrollo de una base de datos de propiedades físicas en ASPEN PLUS para componentes de biocombustibles (Wooley y Putsche, 1996)

## 1. Ficha Bibliográfica

| Campo | Detalle Verificado |
| :--- | :--- |
| **Título original** | *Development of an ASPEN PLUS Physical Property Database for Biofuels Components* *(en documentación de portada también: Development of a Biofuels Physical Property Database for ASPEN+ Simulators)* |
| **Autores** | Robert J. Wooley, Victoria L. Putsche |
| **Año** | 1996 *(abril de 1996)* |
| **Revista / Informe** | Informe técnico NREL: `NREL/TP-425-20685` · `DE96007902` · Categoría UC `1503` · Contrato `DE-AC36-83CH10093` · Tarea `BF521004` (National Renewable Energy Laboratory, Golden, CO) |
| **DOI** | *No consta DOI (informe técnico del U.S. Department of Energy / NREL)* |
| **Ruta del PDF local** | [`Development of an ASPEN PLUS Physical Property Database for Biofuels Components  Wooley, R. J., & Putsche, V. L. (1996).pdf`](file:///F:/universidad/4º/proyectos/Organizacion%20y%20gestion%20de%20proyectos/TFG/Articulos/Development%20of%20an%20ASPEN%20PLUS%20Physical%20Property%20Database%20for%20Biofuels%20Components%20%20Wooley,%20R.%20J.,%20&%20Putsche,%20V.%20L.%20(1996).pdf) |

---

## 2. Resumen Técnico en Español

Los simuladores de procesos químicos comerciales como Aspen Plus (y ChemCAD) carecen en sus bancos de datos estándar de las propiedades termofísicas y termoquímicas de la mayoría de los componentes clave presentes en la conversión bioquímica de biomasa lignocelulósica a etanol (celulosa, xilano, lignina, azúcares en disolución acuosa, enzimas, masa celular microbiana y sólidos solubles no identificados). Para evitar errores de transcripción manual y garantizar la consistencia energética en los balances de materia, energía y combustión, el *National Renewable Energy Laboratory* (NREL) desarrolló en este informe la base de datos interna **`INHSPCD`** (*Inhouse Pure Component Database*) compatible con Aspen Plus, evaluando datos experimentales de literatura, estimaciones por contribución de grupos (método de Joback en PREDICT y regla de Kopp) y regresiones termodinámicas consistentes.

El informe clasifica los 11 componentes definidos en dos categorías operativas dentro del método termodinámico estándar **NRTL** (coeficientes de actividad NRTL en fase líquida, ley de Henry para gases disueltos y ecuación de estado de Redlich-Kwong-Soave para fase vapor, con estado de referencia de gas ideal a $25\ ^\circ\text{C} = 298{,}15\ \text{K}$): (1) **componentes líquidos acuosos con soporte VLE** (`GLUCOSE`, `XYLOSE`, `SOLSLDS`, `SOLUNKN`), que en realidad son sólidos puros pero circulan exclusivamente disueltos en agua y se parametrizan con punto de ebullición normal estimado $> 800\ \text{K}$ y presión de vapor despreciable para impedir su paso a fase vapor en operaciones *flash* o destilación; y (2) **sólidos convencionales definidos por fórmula química o unidad repetitiva** (`CELLULOS`, `XYLAN`, `LIGNIN`, `CELLULAS`, `BIOMASS`, `ZYMO`, `GYPSUM`), para los que solo se requieren peso molecular, entalpía estándar de formación, capacidad calorífica sólida y densidad sólida.

Una regla de modelado esencial establecida por los autores es la equivalencia entre isómeros: dado que las propiedades estimadas no difieren significativamente entre isómeros estructurales, **todos los azúcares C6 emplean las propiedades de `GLUCOSE` y todos los C5 las de `XYLOSE`** (y análogamente sus polímeros). Para cerrar con rigor los balances térmicos de fermentación y combustión en caldera (CHP), el informe deduce las entalpías estándar de formación ($\Delta H_f^\circ$) retrocalculándolas desde las entalpías experimentales o estimadas de combustión ($\Delta H_c^\circ$, Tabla 3) y ajusta la ecuación de volumen molar líquido de Rackett (`RKTZRA`) frente a datos experimentales de densidad de disoluciones acuosas glucosa/agua a $20\ ^\circ\text{C}$ (desviación relativa cuadrática media del $0{,}206\%$ para glucosa y $0{,}352\%$ para xilosa). Finalmente, el Apéndice F documenta la modificación de ruta `PROP-REPLACE NRTL NRTL` / `PROP DHL DHL09` para habilitar la correlación DIPPR de calor específico líquido (`CPLDIP`), advirtiendo de un *bug* existente en Aspen Plus en la fecha del informe.

---

## 3. Datos Cuantitativos Extraídos Relevantes para el TFG

### 3.1. Componentes, fórmulas moleculares y estequiometría de combustión (Tabla 2 y p. 3–4)

| Componente | ID `INHSPCD` | Alias en DB | Fórmula (unidad repetitiva / empírica) | Estado normal | Estequiometría de combustión completa |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Glucosa | `GLUCOSE` | `C6H12O6` | $\text{C}_6\text{H}_{12}\text{O}_6$ | Líquido (acuoso) | $\text{C}_6\text{H}_{12}\text{O}_6 + 6\,\text{O}_2 \to 6\,\text{H}_2\text{O} + 6\,\text{CO}_2$ |
| Xilosa | `XYLOSE` | `C5H10O5` | $\text{C}_5\text{H}_{10}\text{O}_5$ | Líquido (acuoso) | $\text{C}_5\text{H}_{10}\text{O}_5 + 5\,\text{O}_2 \to 5\,\text{H}_2\text{O} + 5\,\text{CO}_2$ |
| Celulosa | `CELLULOS` | `C6H10O5` | $\text{C}_6\text{H}_{10}\text{O}_5$ *(monómero)* | Sólido | $\text{C}_6\text{H}_{10}\text{O}_5 + 6\,\text{O}_2 \to 5\,\text{H}_2\text{O} + 6\,\text{CO}_2$ |
| Xilano | `XYLAN` | `C5H8O4` | $\text{C}_5\text{H}_8\text{O}_4$ *(monómero)* | Sólido | $\text{C}_5\text{H}_8\text{O}_4 + 5\,\text{O}_2 \to 4\,\text{H}_2\text{O} + 5\,\text{CO}_2$ |
| Lignina | `LIGNIN` | `CXHXOX` | $\text{C}_{7{,}3}\text{H}_{13{,}9}\text{O}_{1{,}3}$ | Sólido | $\text{C}_{7{,}3}\text{H}_{13{,}9}\text{O}_{1{,}3} + 10{,}125\,\text{O}_2 \to 6{,}95\,\text{H}_2\text{O} + 7{,}3\,\text{CO}_2$ |
| Biomasa celular | `BIOMASS` | `CHXNXOXSX-1` | $\text{CH}_{1{,}64}\text{N}_{0{,}23}\text{O}_{0{,}39}\text{S}_{0{,}0035}$ | Sólido | $\text{CH}_{1{,}64}\text{N}_{0{,}23}\text{O}_{0{,}39}\text{S}_{0{,}0035} + 1{,}2185\,\text{O}_2 \to 0{,}82\,\text{H}_2\text{O} + \text{CO}_2 + 0{,}0035\,\text{SO}_2 + 0{,}115\,\text{N}_2$ |
| Celulasa (enzima) | `CELLULAS` | `CHXNXOXSX-2` | $\text{CH}_{1{,}57}\text{N}_{0{,}29}\text{O}_{0{,}31}\text{S}_{0{,}007}$ | Sólido | $\text{CH}_{1{,}57}\text{N}_{0{,}29}\text{O}_{0{,}31}\text{S}_{0{,}007} + 1{,}2445\,\text{O}_2 \to 0{,}785\,\text{H}_2\text{O} + \text{CO}_2 + 0{,}007\,\text{SO}_2 + 0{,}145\,\text{N}_2$ |
| *Zymo* (bacteria) | `ZYMO` | `CHXOXNX` | $\text{CH}_{1{,}8}\text{O}_{0{,}5}\text{N}_{0{,}2}$ | Sólido | $\text{CH}_{1{,}8}\text{O}_{0{,}5}\text{N}_{0{,}2} + 1{,}2\,\text{O}_2 \to 0{,}9\,\text{H}_2\text{O} + \text{CO}_2 + 0{,}1\,\text{N}_2$ |
| Sólidos solubles (álamo) | `SOLSLDS` | `CHXOXSX` | $\text{CH}_{1{,}48}\text{O}_{0{,}19}\text{S}_{0{,}0013}$ | Líquido (acuoso) | $\text{CH}_{1{,}48}\text{O}_{0{,}19}\text{S}_{0{,}0013} + 1{,}2763\,\text{O}_2 \to 0{,}74\,\text{H}_2\text{O} + \text{CO}_2 + 0{,}0013\,\text{SO}_2$ |
| Solubles desconocidos | `SOLUNKN` | `CXHOX` | $\text{C}_{0{,}5}\text{H}\text{O}_{0{,}5}$ | Líquido (acuoso) | $\text{C}_{0{,}5}\text{H}\text{O}_{0{,}5} + 0{,}5\,\text{O}_2 \to 0{,}5\,\text{H}_2\text{O} + 0{,}5\,\text{CO}_2$ |
| Yeso | `GYPSUM` | `CASO4-2H2O` | $\text{CaSO}_4\cdot 2\text{H}_2\text{O}$ | Sólido | Inerte |

### 3.2. Propiedades termofísicas y termoquímicas exactas de sólidos (Apéndice D, p. 29)

*Ecuaciones en Aspen Plus (Apéndice E, pp. 30–31):* Volumen molar sólido $V_s = \text{VSPOLY/1}\ (\text{m}^3/\text{kmol})$ constante entre $298{,}15$ y $1000\ \text{K}$ ($\rho_s = M / V_s$); capacidad calorífica sólida $C_{p,s}(T) = C_1 + C_2 T\ [\text{J/(kmol}\cdot\text{K)}]$ (`CPSP01/1..2`, válida $298{,}15\text{–}1000\ \text{K}$; para `GYPSUM`, `CPSP01/1 = 72182`, `CPSP01/2 = 97,343`, `CPSP01/6 = -1,3733e8` en $298\text{–}1400\ \text{K}$).

| ID `INHSPCD` | $M$ ($\text{kg/kmol}$) | $\Delta H_{f,s}^\circ$ a $298{,}15\ \text{K}$ ($\text{J/kmol}$) | $V_s$ (`VSPOLY/1`, $\text{m}^3/\text{kmol}$) | $C_1$ (`CPSP01/1`, $\text{J/(kmol}\cdot\text{K)}$) | $C_2$ (`CPSP01/2`, $\text{J/(kmol}\cdot\text{K}^2)$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `CELLULOS` | `162,1436` | `-9,76362E+08` | `0,10600` | `-11704` | `672,07` |
| `XYLAN` | `132,117` | `-7,62416E+08` | `0,08640` | `-9529,9` *(Ap. A/B: `-9536,3`)* | `547,25` *(Ap. A/B: `547,62`)* |
| `LIGNIN` | `122,493` | `-1,592659E+09` | `0,08170` | `31431,7` | `394,427` |
| `CELLULAS` | `22,8398` | `-7,4944E+07` | `0,01520` | `35533` | `0` |
| `BIOMASS` | `23,238` | `-9,71338E+07` | `0,01549` | `35910` | `0` |
| `ZYMO` | `24,6264` | `-1,305E+08` | `0,01640` | `38409` | `0` |
| `GYPSUM` | `172,168` | `-2,022628E+09` *(DG: `-1,797197E+09`)* | `0,07469` | `72182` *(término $C_6$: `-1,3733E+08`)* | `97,343` |

### 3.3. Propiedades exactas de componentes acuosos con VLE (Apéndice D, p. 29 y Apéndice B)

| Propiedad (Unidades SI) | `GLUCOSE` | `XYLOSE` | `SOLSLDS` | `SOLUNKN` |
| :--- | :---: | :---: | :---: | :---: |
| Peso molecular `MW` ($\text{kg/kmol}$) | `180,16` | `150,132` | `16,5844` | `15,0134` |
| Temperatura crítica `TC` ($\text{K}$) | `1011,1` | `890,42` | `1011,1` | `890,42` |
| Presión crítica `PC` ($\text{Pa}$) | `6,2000E+06` | `6,5777E+06` | `6,2000E+06` | `6,5777E+06` |
| Volumen crítico `VC` ($\text{m}^3/\text{kmol}$) | `0,41650` | `0,34250` | `0,41650` | `0,34250` |
| Punto de ebullición normal `TB` ($\text{K}$, Ap. A/B) | `825,40` | `715,01` | `825,40` | `715,01` |
| Factor acéntrico `OMEGA` (—) | `2,5674` | `2,3042` | `2,5674` | `2,3042` |
| Entalpía formación gas ideal `DHFORM` ($\text{J/kmol}$) | `-1,256903E+09` | `-1,040020E+09` *(Ap. A/B: `-1,040002E+09`)* | `-4,754E+07` | `-1,19E+08` |
| Energía libre Gibbs IG `DGFORM` ($\text{J/kmol}$) | `-9,0933E+08` | — | — | — |
| Parámetro de Rackett `RKTZRA` ($\text{m}^3/\text{kmol}$) | `0,35852` | `0,29936` | `0,09908` | `0,09404` |
| Calor de vaporización Watson `DHVLWT/1` ($\text{J/kmol}$ a $298\ \text{K}$, $a_i=0{,}38$) | `502000` | `4186800` | `4186800` | `4186800` |
| Capacidad calorífica gas ideal `CPIG/1` ($\text{J/(kmol}\cdot\text{K)}$, $250\text{–}1000\ \text{K}$) | `207000` | `170000` | `16900` | `15150` |
| Capacidad calorífica líquida DIPPR `CPLDIP/1` ($\text{J/(kmol}\cdot\text{K)}$, $250\text{–}1000\ \text{K}$) | `207431` | `172857` | `19094` *(Ap. A/B: `19094,8`)* | `17286` |
| Antoine extendido `PLXANT/1..9` (Pa) | `[1182,2; -84682; 0; 0,1564; -175,85; -2,3777e-5; 2; 573,15; 993,15]` | `[481,33; -46623; 0; 0,021007; -64,331; 6,2243e-6; 2; 573,15; 873,15]` *(nota: signo `+64,331` en Ap. D vs `-64,331` en Ap. A/B)* | Igual que `GLUCOSE` | Igual que `GLUCOSE` |

### 3.4. Poderes caloríficos superiores (HHV) y calores de reacción a etanol (Tabla 3)

*(Productos de referencia a $298\ \text{K}$: $\text{H}_2\text{O}$(l) $= -2{,}88043 \times 10^8\ \text{J/kmol}$, $\text{CO}_2$(IG) $= -3{,}93776 \times 10^8\ \text{J/kmol}$, $\text{SO}_2$(IG) $= -2{,}9684 \times 10^8\ \text{J/kmol}$.)*

| Compuesto | $M$ ($\text{kg/kmol}$) | HHV calculado en ASPEN ($\text{J/kmol}$) | HHV calculado en ASPEN ($\text{BTU/lb}$) | $\Delta H_{\text{rxn}}$ a EtOH (ASPEN, $\text{J/kmol}$) | $\Delta H_{\text{rxn}}$ literatura ($\text{kcal/gmol}$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `GLUCOSE` | `180,16` | `2,81776E+09` | `6728,70` | `8,45388E+07` (`20,19 kcal/mol`) | `19,6` |
| `XYLOSE` | `150,132` | `2,35178E+09` | `6739,21` | `7,41032E+07` (`17,70 kcal/mol`) | `15,5` |
| `CELLULOS` | `162,1436` | `2,81312E+09` | `7464,04` | — | — |
| `XYLAN` | `132,117` | `2,34787E+09` | `7645,41` | — | — |
| `LIGNIN` | `122,493` | `3,26548E+09` | `11468,88` | — | — |
| `BIOMASS` | `23,238` | `5,31676E+08` | `9843,14` | — | — |
| `ZYMO` | `24,6264` | `5,20125E+08` | `9086,41` | — | — |
| `CELLULAS` | `22,8398` | `5,44906E+08` | `10263,95` | — | — |
| `SOLSLDS` | `16,5844` | `5,53575E+08` | `14360,25` | — | — |
| `SOLUNKN` | `15,0134` | `2,16411E+08` | `6201,34` | — | — |
| Etanol (`EtOH`) | `46,0691` | `1,36661E+09` | `12762,04` | — | — |

---

## 4. Aplicación Directa en Nuestro TFG

1. **Base de componentes *User Added* en ChemCAD y diccionario termofísico en Python (Apartado 5.3 y Anexos 7.1–7.2):**
   - Proporciona las propiedades exactas ($M$, $V_s \to \rho_s$, $C_{p,s}(T)$, $\Delta H_f^\circ$, $\Delta H_{\text{comb}}$) para definir en Python y, si se requiere en ChemCAD (*User Added Components*), los componentes lignocelulósicos y biológicos no presentes en DIPPR: celulosa/glucano (`CELLULOS`), xilano/hemicelulosa (`XYLAN`), lignina (`LIGNIN`), glucosa (`GLUCOSE`), xilosa (`XYLOSE`), enzima (`CELLULAS`), masa celular (`BIOMASS`), sólidos solubles (`SOLSLDS`) y yeso (`GYPSUM`), junto con la regla de isómeros para galactano/arabinano y galactosa/arabinosa.
   - Respalda directamente las tablas compiladas en [`16_Futuras_Mejoras_y_Feedback_Docente.md`](../16_Futuras_Mejoras_y_Feedback_Docente.md) y [`17_Parametros_Ecuaciones_Simulacion_Literatura.md`](../17_Parametros_Ecuaciones_Simulacion_Literatura.md) (Sección 1).
2. **Selección del paquete termodinámico NRTL en ChemCAD (`Z-01`, `Z-02`, `V-101`, `SC-01`):**
   - Justifica metodológicamente emplear **NRTL** para la fase líquida polar agua–etanol–ácidos orgánicos–furfural junto con ley de Henry / ecuación de estado cúbica para gases disueltos ($\text{CO}_2$, $\text{CH}_4$) en `Z-01`, `Z-02`, `A-02` y `SC-01`.
3. **Balances de calor de reacción en reactores (`R-01`, `R-02`, `R-03`, `BF-01`, `BF-02`) y potencia térmica de lignina en caldera/CHP (`M-01`):**
   - Las entalpías estándar de formación ($\Delta H_f^\circ$) permiten calcular rigurosamente los calores de hidrólisis ácida/enzimática y de fermentación exotérmica (necesarios para dimensionar los lazos de refrigeración en `BF-01` y `BF-02`, p. ej. $\Delta H_{\text{rxn}} \approx -84{,}5\ \text{MJ/kmol}$ glucosa o $-20{,}19\ \text{kcal/mol}$, exotérmica según el convenio de signos de la Tabla 3 donde HHV reactivo $>$ HHV etanol), así como el poder calorífico superior de la torta rica en lignina (`LIGNIN`, $\text{HHV} = 3{,}265\ \text{GJ/kmol} \approx 26{,}66\ \text{MJ/kg}$) enviada a valorización energética / cogeneración (`M-01`) o al digestor `DA-01`.
