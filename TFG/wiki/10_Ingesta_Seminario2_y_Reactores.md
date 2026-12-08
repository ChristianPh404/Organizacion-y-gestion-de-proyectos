---
tipo: fuente
area: proceso
estado: activo
actualizado: 2026-11-29
fuentes: ["F:\\universidad\\Mi_TFG\\Doc\\Seminario2.tex", "F:\\universidad\\Mi_TFG\\Doc\\transcripcion_0.txt", "F:\\universidad\\Mi_TFG\\Doc\\transcripcion_1.txt"]
---

# 10 — Ingesta: `Seminario2` (Decisiones Base del TFG) y Ecuaciones de Reactores

[⬅ Índice (`index.md`)](index.md) | [Ingeniería de Proceso](03_Ingenieria_Proceso_y_Balances.md) | [Hoja de Ruta](06_Hoja_Ruta_y_Pendientes.md)

---

## 1. Contexto Académico y Decisiones de Diseño Capturadas de `Seminario2.tex`

- **Tutorización / enfoque diferenciador:** Propuesta dialogada con el **Prof. Javier Ochando** enfocada a la **vía enzimática + Organosolv** (frente al enfoque puramente químico) para valorizar integralmente la biomasa en bioetanol 2G, lignina técnica, biogás, biofertilizante y sulfato de amonio.
- **Alternativa estratégica documentada (Furfural vs. Bioetanol C5):** Tras `F-01`, la fracción líquida rica en xilosa podría haberse orientado a producir furfural (evitando `A-01` y `BF-01` y la combustión del carbón activo), pero se optó por maximizar la producción de bioetanol 2G.
- **Justificaciones constructivas ya fijadas:**
  1. **Tornillos sin fin cerrados (`J-01`, `J-02`)** en lugar de cintas abiertas tras el molino para evitar pérdidas de sólidos finos y polvo.
  2. **Separación de PSSF en dos equipos dedicados (`R-03` + `BF-02`):** Aunque algunos artículos usan un único reactor discontinuo, se divide en presacarificación ($50\,{}^{\circ}\text{C}$) y SSF ($35\,{}^{\circ}\text{C}$) para permitir operación continua y control térmico/pH independiente (reforzado en `MPRE` con el cambiador `E-03` entre ambos).
  3. **Seguridad química:** Atención específica a riesgo **ATEX / toxicidad de $\text{NH}_3$** en `TN-01` y **corrosividad de $\text{H}_2\text{SO}_4$** en `R-01` (selección de AISI 316L / Alloy 20).
  4. **Destino de $\text{CO}_2$ biogénico (corriente 30 de `A-02`):** Comercializable si existe consumidor industrial cercano; en caso contrario, balance de carbono neutro (biogénico del olivar).

---

## 2. Lista de 6 Mejoras Obligatorias para el Paso `MPRE` $\to$ PFD (`Flujo`)

Extraídas directamente de las *Posibles mejoras* de `Seminario2.tex` para incorporar al siguiente entregable CAD:
1. Representar explícitamente la **generación eléctrica de autoconsumo + red de vapor calefactor** saliendo de la unidad de cogeneración `Q-01`.
2. **Numerar y especificar el 100 % de las corrientes** de entrada y salida en la tabla de balance de materia del PFD.
3. Incluir las **corrientes de servicios auxiliares (refrigeración y calefacción)** en cada intercambiador (`E-01`, `E-03`, `E-04`, `E-05`, `E-06`).
4. Dibujar los **tanques de almacenamiento** reales de materias primas, reactivos y productos finales (sustituyendo los rombos genéricos de frontera del diagrama simbólico).
5. Incluir una **torre de refrigeración en circuito cerrado** (`TR-01`, ya prevista en el Área 9 de Implantación) para condensadores e intercambiadores y minimizar el consumo de agua de red.
6. Integrar los balances preliminares ya planteados en `Seminario2.tex`:
   - **Separador Flash `V-101`:** ecuación de Rachford-Rice ($\sum \frac{z_i(K_i-1)}{1+\psi(K_i-1)} = 0$), pendiente sustituir las $K_i$ hipotéticas ($3,0$ / $0,05$) por valores termodinámicos reales de Aspen Plus / ChemCAD.
   - **Deshidratación centrífuga:** reducción de humedad de torta del $70\%$ al $22\%$ b.h. ($S = 384,6\text{ kg/h}$ por cada $1.000\text{ kg/h}$ de alimentación).

---

## 3. Metodología de Dimensionamiento de Reactores (`transcripcion_0.txt` y `transcripcion_1.txt`)

Apuntes de Ingeniería de la Reacción Química directamente aplicables al dimensionamiento de `R-01`, `R-02`, `BF-01` y `BF-02`:
- **Batería de $N$ CSTR en serie (`transcripcion_0.txt`):**
  - Para cinéticas de orden positivo, dividir el volumen total en $N$ reactores CSTR en serie ($\tau_{\text{global}} = N \cdot \tau_i$) crea un perfil escalonado de concentraciones que **reduce drásticamente el volumen necesario** frente a un único CSTR (p. ej., para 1er orden con $X = 90\%$: $1\text{ CSTR} \to 18\text{ h}$; $2\text{ CSTR} \to 8,64\text{ h}$; $3\text{ CSTR} \to 6,9\text{ h}$; $\text{PFR} \to 4,6\text{ h}$).
  - **Aplicación directa al TFG:** Justifica teóricamente dividir la fermentación de gran tiempo de residencia (`BF-01`, $96\text{ h}$) o la secuencia PSSF (`R-03` $50\,{}^{\circ}\text{C}$ + `BF-02` $35\,{}^{\circ}\text{C}$) en tanques en serie con condiciones independientes de $T$ y $\text{pH}$.
- **Reactor PFR ideal, no isotermo y con recirculación (`transcripcion_1.txt`):**
  - Equivalencia cinética entre PFR continuo y reactor discontinuo mezcla perfecta (pero mayor productividad del PFR al eliminar tiempos muertos de carga/descarga/limpieza).
  - En régimen no isotermo/no adiabático con camisa ($dA = \pi D\,dz$), resolución numérica acoplada del balance de materia y entálpico a lo largo de $z \in [0, L]$.
  - En PFR con recirculación ($R = F_R/F$), $\tau$ se corrige por $(1+R)$ y permite modelar desviaciones de mezcla axial entre PFR ideal ($R=0$) y CSTR ($R \to \infty$).
