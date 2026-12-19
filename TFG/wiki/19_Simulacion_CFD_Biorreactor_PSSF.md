---
tipo: guia-tecnica
proyecto: TFG-Biorrefineria-Oleicola
equipo: BF-02 (Biorreactor PSSF C6)
actualizado: 2026-12-14
---

# 19. Guía de Simulación CFD del Biorreactor PSSF (`BF-02`)

> **Objetivo:** Definir los parámetros reales de planta, el modelo reológico no newtoniano y el procedimiento paso a paso para ejecutar la simulación CFD hidrodinámica de un tanque de la batería **`BF-02`** (sacarificación y fermentación simultáneas de hexosas con *Saccharomyces cerevisiae*), validando el grado de mezcla, la ausencia de zonas muertas (*cavernas*) y el esfuerzo cortante sobre el cultivo.

---

## 1. Por qué simular `BF-02` y qué software usar

De los equipos de la biorrefinería, un tanque de la batería **`BF-02`** es el candidato óptimo para el análisis CFD porque:
1. Opera con un *slurry* lignocelulósico **no newtoniano** pseudoplástico con posible esfuerzo umbral (*Herschel-Bulkley* / *Power-Law*), donde la mezcla deficiente genera zonas muertas ácidas o gradientes térmicos letales para *S. cerevisiae*.
2. Requiere un compromiso estricto entre **velocidad de mezcla suficiente** (para evitar sedimentación de fibra y mantener homogéneo el pH $4{,}8$ y los $35{,}0\,{}^{\circ}\text{C}$) y **bajo esfuerzo cortante** (para no dañar la pared celular de la levadura ni desnaturalizar el cóctel `Cellic CTec2`).

### Selección de software
- **Opción recomendada para el TFG — Autodesk CFD** *(licencia educativa gratuita + integración directa con AutoCAD/Inventor)*:
  - Soporta nativamente modelos no newtonianos **Power Law** y **Herschel-Bulkley**, así como **Regiones Rotativas** (*Rotating Regions* / MRF o transitorio) para el rodete.
  - Es ideal para obtener campos de velocidad, tiempo de mezcla, potencia absorbida, esfuerzo cortante en puntas de pala y detección de zonas muertas sobre fluido pseudo-homogéneo.
- **Alternativa avanzada — ANSYS Fluent** *(versión Student o licencia UGR)*:
  - Recomendada únicamente si se desea ampliar el estudio a **flujo multifase** (partículas sólidas Euler-Euler + burbujeo de $\text{CO}_2$ biogénico) o acoplar cinética bioquímica mediante *User-Defined Functions* (UDF).

---

## 2. Datos de Diseño Verificados de `BF-02` (`tfg.db` / Tomo I)

| Parámetro | Valor de Diseño | Origen / Trazabilidad |
| :--- | :---: | :--- |
| **Configuración de batería** | **$9 + 1$ tanques** ($V_{\text{total}} = 3\,926{,}0\text{ m}^3$) | `tfg.db` (`envolvente_equipos`, gob. **B-2**) |
| **Volumen geométrico unitario** | **$436{,}2\text{ m}^3$** ($V_{\text{útil}} = 349{,}0\text{ m}^3$ al $80\,\%$) | [18_Trazabilidad_Scripts_Tomo1.md](18_Trazabilidad_Scripts_Tomo1.md) |
| **Dimensiones de un tanque** | **$D_T = 6{,}32\text{ m}$, $H = 13{,}90\text{ m}$** ($H/D_T \approx 2{,}20$) | [anexo7_2_diseno_equipos.tex](../TOMO1/anexo7_2_diseno_equipos.tex) |
| **Potencia específica de diseño** | **$P/V = 0{,}15\text{ kW/m}^3$** ($\approx 52{,}3\text{ kW}$/tanque útil) | `Doran (2013)` / `diseno_equipos.py` |
| **Condiciones de operación** | **$T = 35{,}0\,{}^{\circ}\text{C}$, $P = 1{,}5\text{ bar}$ abs, $\text{pH } 4{,}80$** | Corriente `C-39b` (`tfg.db`) |
| **Densidad media del *slurry*** | **$\rho = 1\,015\text{ kg/m}^3$** | `corrientes_proceso` (`39b`) |
| **Fracción másica de sólidos** | **$6{,}67\,\%$ (`B-2`) a $8{,}27\,\%$ (`B-1`)** (tras `R-03`) | `corrientes_proceso` (`39b`) |
| **Tiempo de residencia / ciclo** | **$48\text{ h}$** (conversión objetivo $99{,}9\,\%$, $34{,}6\text{ g/L}$ EtOH) | `cinetica_reactores` ([17_Parametros_Ecuaciones_Simulacion_Literatura.md](17_Parametros_Ecuaciones_Simulacion_Literatura.md)) |

---

## 3. Geometría Recomendada para el Modelo 3D (CAD)

Para no disparar el coste computacional manteniendo realismo industrial:
1. **Tanque cilíndrico vertical** con fondo toriesférico o semielíptico ($D_T = 6{,}32\text{ m}$, altura de líquido $H_L = 11{,}1\text{ m}$ para el $80\,\%$ de llenado útil; se puede modelar solo el volumen ocupado por el líquido con superficie libre tipo *symmetry/slip* arriba).
2. **4 deflectores (*baffles*) verticales** a $90^\circ$ de ancho estándar $B = D_T / 10 \approx 0{,}63\text{ m}$ y separación de pared $D_T / 50 \approx 0{,}13\text{ m}$ (imprescindibles para evitar vórtice sólido y generar flujo axial).
3. **Sistema de agitación multietapa de bajo cizallamiento** (por la relación $H_L / D_T \approx 1{,}76$):
   - **Opción A (flujo axial suave):** doble o triple rodete **hydrofoil** (tipo Lightnin A310 o pala inclinada a $45^\circ$, *Pitched Blade Turbine*, $D_a = 0{,}40\,D_T \approx 2{,}53\text{ m}$) montados sobre eje central.
   - **Opción B (alta viscosidad):** cinta helicoidal + áncora si se estudia la fase inicial previa a la licuefacción completa.
4. **Volúmenes de Región Rotativa (*Rotating Regions*):** cilindro envolvente alrededor de cada rodete ($D_{\text{rot}} \approx 1{,}15\,D_a$, altura $\approx 1{,}5\times$ altura de pala) sin intersecar los deflectores.

---

## 4. Modelo Reológico No Newtoniano (Herschel-Bulkley / Power-Law)

En `BF-02` el *slurry* ya ha pasado 4 horas de licuefacción enzimática en `R-03` (`50 °C`), por lo que su viscosidad aparente es muy inferior a la de la pulpa fresca, pero sigue mostrando comportamiento pseudoplástico ($n < 1$):

$$\tau = \tau_0 + K\,\dot{\gamma}^{\,n} \qquad \Longrightarrow \qquad \mu_{\text{app}}(\dot{\gamma}) = \frac{\tau_0}{\dot{\gamma}} + K\,\dot{\gamma}^{\,n-1}$$

- **Parámetros orientativos de partida para el análisis de sensibilidad** *(a contrastar en la memoria según el avance de la hidrólisis en `R-03`)*:
  - **Caso licuado (`t = 4 h` tras `R-03`, $w_s \approx 6{,}7\,\%$):** $\tau_0 \approx 1\text{--}5\text{ Pa}$, $K \approx 0{,}15\text{--}0{,}60\text{ Pa}\cdot\text{s}^n$, $n \approx 0{,}45\text{--}0{,}65$.
  - **Caso conservador (carga inicial / baja licuefacción):** $\tau_0 \approx 10\text{--}20\text{ Pa}$, $K \approx 1{,}0\text{--}3{,}0\text{ Pa}\cdot\text{s}^n$, $n \approx 0{,}35\text{--}0{,}50$.
- **Regla numérica obligatoria (límites de viscosidad):**
  - En Autodesk CFD y Fluent fija siempre **$\mu_{\text{mín}} = 0{,}001\text{ Pa}\cdot\text{s}$** (agua a $35\,{}^{\circ}\text{C} \approx 0{,}00072\text{ Pa}\cdot\text{s}$) y **$\mu_{\text{máx}} = 20\text{--}50\text{ Pa}\cdot\text{s}$** para evitar divergencia matemática cuando $\dot{\gamma} \to 0$ en las esquinas del tanque.

---

## 5. Procedimiento Paso a Paso en Autodesk CFD

1. **Preparación de la geometría (Inventor / AutoCAD 3D):**
   - Crea el sólido del volumen de fluido interno (cilindro + fondo menos eje, palas y deflectores) y el/los cilindro(s) de la **Región Rotativa** rodeando cada rodete.
   - Exporta como `.sat`, `.step` o abre directamente en Autodesk CFD desde Inventor.
2. **Asignación de materiales:**
   - **Fluido principal:** crea un material personalizado *Slurry Lignocelulósico SSF* con $\rho = 1\,015\text{ kg/m}^3$ y método de viscosidad **Herschel-Bulkley** (o **Power Law** si $\tau_0 \approx 0$), introduciendo $K$, $n$, $\tau_0$ y los límites $\mu_{\text{mín}}/\mu_{\text{máx}}$.
   - **Región rotativa:** asigna el **mismo fluido** y define el tipo de volumen como *Rotating Region* con la velocidad de giro nominal de diseño ($N \approx 45\text{--}65\text{ rpm}$, comprobando que el número de potencia $N_p$ arroje $P \approx 52\text{ kW}$).
3. **Condiciones de contorno:**
   - **Superficie libre superior del líquido:** *Slip / Symmetry* (tensión tangencial nula).
   - **Paredes del tanque y deflectores:** *No-slip* (condición por defecto, velocidad cero).
   - **Simulación de operación continua o lote:** para analizar mezcla interna basta dominio cerrado; si se quiere verificar cortocircuito en alimentación, añadir caudal de entrada `C-39b` ($54{,}83\text{ m}^3\text{/h}$ repartidos entre los $9$ tanques activos $\approx 6{,}09\text{ m}^3\text{/h}$ por tanque) y salida por rebose/fondo.
4. **Mallado (*Mesh*):**
   - Activa *Autosize* y aplica **refinamiento local** en los bordes de ataque de las palas del rodete y en la **interfaz** entre la Región Rotativa y el fluido estacionario (malla uniforme a ambos lados de la interfaz).
   - Añade capa límite (*Wall Layers*: 3–5 capas) en paredes del tanque y palas.
5. **Configuración del resolvedor (*Physics & Solve*):**
   - Comienza en régimen **estacionario (MRF)** con modelo de turbulencia **SST $k$-$\omega$** (o **Laminar** si el número de Reynolds de agitación $\text{Re}_a = \rho N D_a^2 / \mu_{\text{app}} < 100$) y esquema advectivo **ADV 5**.
   - **Rampa de arranque:** en las primeras iteraciones, sube la velocidad de giro progresivamente (25 % $\to$ 50 % $\to$ 100 % rpm) para evitar picos bruscos de viscosidad.
   - Si quieres capturar con precisión el tamaño de la caverna alrededor del rodete, pasa después a **Transitorio (*Transient Moving Mesh*)** usando el resultado estacionario como condición inicial.
6. **Postprocesado — Qué extraer para el Tomo I:**
   - **Mapa de velocidad ($v$, $\text{m/s}$) en plano vertical axial:** verificar que no existen zonas estancadas ($v < 0{,}05\text{ m/s}$) en el fondo ni tras los deflectores.
   - **Mapa de velocidad de corte ($\dot{\gamma}$, $\text{s}^{-1}$) y esfuerzo cortante ($\tau$, $\text{Pa}$):** comprobar que el valor máximo en punta de pala se mantiene por debajo del umbral de daño celular para *S. cerevisiae* y que la velocidad periférica de pala es $\le 3{,}5\text{--}4{,}5\text{ m/s}$.
   - **Par y potencia al eje ($P = 2\pi N M$):** contrastar con los $52{,}3\text{ kW}$ estimados en [diseno_equipos.py](../../Programacion/diseno_equipos.py) ($P/V = 0{,}15\text{ kW/m}^3$).
   - **Ensayo numérico de trazador (*Scalar Mixing*):** inyectar un pulso escalar en la parte superior y medir el tiempo de homogeneización al $95\,\%$ ($\theta_{95}$), verificando que $\theta_{95} \ll \tau_{\text{reacción}}$ ($48\text{ h}$).

---

## 6. Conexiones con el Resto del TFG
- **Cálculo y cinética:** [17_Parametros_Ecuaciones_Simulacion_Literatura.md](17_Parametros_Ecuaciones_Simulacion_Literatura.md) y [13_Formulario_Ecuaciones_de_Diseno.md](13_Formulario_Ecuaciones_de_Diseno.md)
- **Trazabilidad Python / `tfg.db` / Tomo I:** [18_Trazabilidad_Scripts_Tomo1.md](18_Trazabilidad_Scripts_Tomo1.md) y [09_Motor_Calculo_Python_y_Bases_Datos.md](09_Motor_Calculo_Python_y_Bases_Datos.md)
- **Ingeniería de proceso:** [03_Ingenieria_Proceso_y_Balances.md](03_Ingenieria_Proceso_y_Balances.md) y [15_Proceso_Paso_a_Paso_Equipos_Corrientes_y_Ecuaciones.md](15_Proceso_Paso_a_Paso_Equipos_Corrientes_y_Ecuaciones.md)
