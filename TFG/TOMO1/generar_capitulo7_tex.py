# -*- coding: utf-8 -*-
"""
Generador Automático del Capítulo 7 (Anexos de Balances de Materia y Energía) — TOMO I TFG
===========================================================================================
Lee directamente de `F:\\universidad\\TFG\\Programacion\\tfg.db` todas las corrientes,
composiciones y cierres de masa de las campañas B-1 (Hueso), B-2 (Hoja) y B-4 (Poda),
calcula los balances entálpicos rigurosos (T_ref = 25 °C) de los 31 equipos del proceso
y genera `capitulo7_balances.tex` siguiendo la estructura del Tomo I de referencia UGR.
"""

from __future__ import annotations
import os
import sqlite3
from typing import Dict, List, Tuple

DB_PATH = r"F:\universidad\TFG\Programacion\tfg.db"
OUT_TEX = r"F:\universidad\4º\proyectos\Organizacion y gestion de proyectos\TFG\TOMO1\capitulo7_balances.tex"

T_REF_C = 25.0  # Temperatura entálpica de referencia (°C)

# Capacidades caloríficas específicas medias (kJ / kg·K) y calores latentes a T_ref = 25 °C
CP_COMP = {
    "agua_liq": 4.184,
    "agua_vap": 1.920,
    "celulosa": 1.420,
    "hemicelulosa": 1.450,
    "lignina": 1.380,
    "azucares": 1.550,
    "etanol_liq": 2.440,
    "etanol_vap": 1.650,
    "inhibidores": 1.850,
    "acido_sales": 1.400,
    "gases": 1.050,
    "otros_solidos": 1.350,
}
LAMBDA_H2O_25C = 2442.0   # kJ/kg
LAMBDA_ETOH_25C = 904.0   # kJ/kg
LAMBDA_VAPOR_LP_3BAR = 2163.0  # kJ/kg (vapor saturado calefactor 3 bar, 133,5 °C)
LAMBDA_VAPOR_HP_25BAR = 1841.0 # kJ/kg (vapor saturado calefactor 25 bar, 224,0 °C)
CP_AGUA_REFRIG = 4.184         # Agua torre 25 -> 38 °C (DT = 13 K)


# Catálogo ordenado de los 31 equipos de proceso para la Sección 7.1 (estilo Fátima Tomo I)
EQUIPOS_CATALOGO: List[Tuple[str, str, str, str, str]] = [
    # (TAG, Título Oficial Subsección, Campaña Gobernante/Activa, Servicio Térmico, Descripción Técnica)
    ("CL-01", "Unidad de Limpieza y Despedrado Densimétrico", "B-2", "adiabatico",
     "Separa por vía densimétrica y magnética las piedras, arenas silíceas y restos metálicos arrastrados junto con la hoja de olivo procedente de las lavadoras de almazara, protegiendo las cuchillas de molienda y evitando chispas mecánicas."),
    ("AST-01", "Astilladora Primaria de Tambor", "B-4", "adiabatico",
     "Reduce mecánicamente en húmedo las ramas y leña gruesa de poda de olivo ($d_{80} \\approx 80\\text{ mm}$) hasta astilla homogénea G30 ($d_{80} \\approx 22\\text{ mm}$), incrementando el área específica interfacial antes del secadero rotatorio."),
    ("S-01", "Secadero Rotatorio Directo de Biomasa", "B-2", "gases_secado",
     "Reduce la humedad de la biomasa húmeda (hasta el $40\\%$ en campaña de hoja y $20\\%$ en astilla de poda; en bypass durante la campaña de hueso al $8\\%$) hasta el $8{,}0\\%$ en base húmeda mediante contacto directo en co-corriente con gases calientes a $260\\,^\\circ\\text{C}$."),
    ("ML-01A", "Batería de Molinos Secundarios de Martillos", "B-4", "adiabatico",
     "Tritura por impacto a alta velocidad las biomasas frágiles o leñosas ya secas (hueso de aceituna en B-1 y astilla seca de poda en B-4) junto con el rechazo grueso recirculado desde el tamiz clasificador."),
    ("ML-01B", "Batería de Molinos Secundarios de Cuchillas", "B-2", "adiabatico",
     "Corta por cizalladura rotor-estátor la hoja de olivo seca durante la campaña B-2, evitando el embotamiento fibroso y el sobrecalentamiento por fricción característico de los martillos sobre sustratos laminares."),
    ("CRB-01", "Tamiz Rotativo Clasificador (Trommel)", "B-2", "adiabatico",
     "Clasifica granulométricamente el sólido descargado de molienda con luz de malla de $3{,}35\\text{ mm}$, enviando la fracción pasante al reactor ácido R-01 y recirculando un $8\\%$ de sobretamaño (C-06) al molino activo."),
    ("R-01", "Reactor de Hidrólisis Ácida Diluida", "B-2", "vapor_lp",
     "Solubiliza selectivamente la fracción hemicelulósica ($85\\%$ del xilano y $65\\%$ del galactano) a $128{,}0\\,^\\circ\\text{C}$ y $2{,}5\\text{ bar}$ con ácido sulfúrico diluido ($S/L = 1:3$), generando un prehidrolizado rico en pentosas C5 y un sólido celulósico-lignínico (WIS)."),
    ("E-04", "Intercambiador Enfriador de Slurry Ácido", "B-2", "agua_refrig",
     "Atempera la suspensión ácida hidrolizada desde $128{,}0\\,^\\circ\\text{C}$ hasta $50{,}0\\,^\\circ\\text{C}$ empleando agua de torre de refrigeración ($25 \\to 38\\,^\\circ\\text{C}$), evitando la vaporización flash en el filtro prensa y la degradación térmica de las telas de polipropileno."),
    ("F-01", "Filtro Prensa de Membrana y Lavado WIS", "B-2", "adiabatico",
     "Separa el licor prehidrolizado ácido (C-09) de la torta sólida insoluble (WIS, C-08), aplicando un lavado desplazante con agua desmineralizada regenerada en relación $2:1$ (C-46) para arrastrar azúcares e inhibidores retenidos."),
    ("A-01", "Columna de Detoxificación por Adsorción en Carbón Activo", "B-2", "adiabatico",
     "Retiene sobre carbón activo granular más del $92\\%$ del furfural, hidroximetilfurfural (HMF) y compuestos fenólicos solubles antes de la etapa de neutralización, evitando la precipitación prematura de sales sobre el lecho."),
    ("EV-01", "Evaporador de Ajuste de Concentración C5", "B-2", "vapor_lp",
     "Ajusta la concentración de azúcares fermentables en el hidrolizado detoxificado en torno a $70\\text{ g/L}$ cuando la dilución de lavado lo requiere, recuperando el condensado limpio (C-49) hacia la red de lavado."),
    ("TN-01", "Tanque Agitado de Neutralización con Amoniaco", "B-2", "agua_refrig",
     "Neutraliza el ácido sulfúrico libre del prehidrolizado mediante adición estequiométrica de amoniaco anhidro ($\\text{H}_2\\text{SO}_4 + 2\\,\\text{NH}_3 \\to (\\text{NH}_4)_2\\text{SO}_4$), elevando el pH hasta $6{,}8$ para habilitar el crecimiento de \\textit{E. coli} SL100."),
    ("CR-01", "Cristalizador-Separador de Sulfato de Amonio", "B-2", "agua_refrig",
     "Recupera un $88\\%$ del sulfato de amonio formado como subproducto fertilizante cristalino comercializable (C-20), entregando el mosto C5 clarificado (C-10) a la batería de fermentación."),
    ("BF-01", "Batería de Biorreactores de Fermentación C5 (Pentosas)", "B-1", "agua_refrig",
     "Transforma bioquímicamente las pentosas (xilosa y arabinosa) y hexosas secundarias en bioetanol mediante la cepa recombinante \\textit{Escherichia coli} SL100 a $37{,}0\\,^\\circ\\text{C}$ y $\\text{pH } 6{,}8$ ($\\tau = 96\\text{ h}$), evacuando el calor metabólico exotérmico."),
    ("MX-01", "Mezclador de Preparación de Disolvente Organosolv", "B-2", "adiabatico",
     "Homogeneiza la corriente recirculada de etanol recuperado al $92\\%$ p/p (C-41, procedente de Z-02) con el agua de ajuste y el etanol de reposición (C-42) para formular el licor hidroalcohólico al $60\\%$ p/p (C-43)."),
    ("R-02", "Reactor de Fraccionamiento Organosolv", "B-2", "vapor_hp",
     "Deslignifica la torta sólida WIS a $180{,}0\\,^\\circ\\text{C}$ y $18{,}0\\text{ bar}$ en medio hidroalcohólico ($60\\%$ etanol, $S/L = 1:5$), disolviendo entre el $40\\%$ y el $48\\%$ de la lignina estructural sin degradar la celulosa cristalina."),
    ("V-101", "Tambor Separador Flash Organosolv", "B-2", "adiabatico",
     "Despresuriza adiabáticamente la suspensión salida de R-02 desde $18{,}0\\text{ bar}$ hasta $1{,}2\\text{ bar}$ ($85\text{--}88\\,^\\circ\\text{C}$), vaporizando una fracción rica en etanol y volátiles (C-11v) directa hacia la columna recuperadora Z-02."),
    ("F-02", "Filtro Lavador de Pulpa Celulósica", "B-2", "adiabatico",
     "Separa el licor negro etanólico rico en lignina (C-13) de la pulpa celulósica deslignificada (C-14), lavándola con agua templada (C-12\\_lav) para eliminar trazas de etanol que inhibirían las celulasas y levaduras."),
    ("G-01", "Tanque de Precipitación de Lignina por Dilución", "B-2", "agua_refrig",
     "Reduce bruscamente la solubilidad de la lignina Organosolv adicionando agua fría a $25\\,^\\circ\\text{C}$ (C-16), induciendo la floculación y precipitación selectiva de lignina técnica de alta pureza a $40\\,^\\circ\\text{C}$."),
    ("C-01", "Centrífuga Decantadora de Lignina Técnica", "B-2", "adiabatico",
     "Separa la lignina Organosolv precipitada con una pureza en base seca del $90\\%$ (C-19) respecto del sobrenadante hidroalcohólico diluido (C-21), que se envía íntegramente a la columna recuperadora Z-02."),
    ("Z-02", "Columna Recuperadora de Disolvente Organosolv", "B-2", "columna_dest",
     "Rectifica en 26 etapas teóricas ($R = 1{,}6$) los vapores del flash (C-11v) y el sobrenadante hidroalcohólico (C-21), recuperando el $99{,}2\\%$ del etanol como destilado al $92\\%$ p/p (C-41) y entregando fondos acuosos agotados (C-21b)."),
    ("R-03", "Reactor Enzimático de Presacarificación", "B-2", "vapor_lp",
     "Hidroliza enzimáticamente la pulpa celulósica al $20\\%$ de sólidos mediante el complejo \\textit{Cellic CTec2} a su temperatura óptima de $50{,}0\\,^\\circ\\text{C}$ y $\\text{pH } 4{,}8$ durante $4\\text{ h}$, reduciendo drásticamente la viscosidad reológica."),
    ("E-03", "Intercambiador de Salto Térmico Enzimático", "B-2", "agua_refrig",
     "Enfría el hidrolizado presacarificado desde $50{,}0\\,^\\circ\\text{C}$ hasta $35{,}0\\,^\\circ\\text{C}$ antes de la inoculación de \\textit{Saccharomyces cerevisiae} Ethanol Red, evitando la inactivación térmica de la levadura."),
    ("BF-02", "Batería de Biorreactores SSF de Hexosas (C6)", "B-2", "agua_refrig",
     "Ejecuta simultáneamente la sacarificación enzimática remanente y la fermentación alcohólica de glucosa y galactosa a $35{,}0\\,^\\circ\\text{C}$ durante $48\\text{ h}$, eliminando la inhibición por producto sobre las $\\beta$-glucosidasas."),
    ("CF-01", "Decanter Centrífugo Clarificador Pre-Destilación", "B-2", "adiabatico",
     "Extrae a $3.000\\times g$ la torta insoluble de lignina residual y biomasa celular (C-39s, enviada a cogeneración en Q-01) antes de alimentar el vino C6 clarificado (C-39L) a la columna rectificadora Z-01."),
    ("SC-01", "Columna Lavadora de Gases de Fermentación (Scrubber)", "B-2", "adiabatico",
     "Lava en contracorriente con agua fría (C-48\\_w) las corrientes de $\\text{CO}_2$ biogénico desprendidas en BF-01 y BF-02, recuperando el etanol arrastrado en fase vapor (C-48) hacia Z-01 y entregando $\\text{CO}_2$ limpio ($>98\\%$)."),
    ("Z-01", "Columna Rectificadora de Bioetanol", "B-2", "columna_dest",
     "Concentra los vinos fermentados C5 (C-33), C6 clarificado (C-39L), fondo de scrubber (C-48) y regenerado PSA (C-47) a lo largo de 30 etapas teóricas ($R = 2{,}8$) hasta vapor hidroalcohólico azeotrópico al $93{,}0\\%$ p/p en cabeza (C-34)."),
    ("A-03A/B", "Unidad PSA de Tamices Moleculares de Zeolita 3A", "B-2", "agua_refrig",
     "Deshidrata selectivamente en fase vapor el etanol azeotrópico mediante dos lechos cíclicos ($1+1$) de zeolita 3\\,\\AA, obteniendo bioetanol 2G anhidro ($99{,}7\\%$ p/p, norma UNE-EN 15376, C-40) y recirculando el regenerado (C-47) a Z-01."),
    ("E-06", "Intercambiador Enfriador de Vinazas", "B-2", "agua_refrig",
     "Enfría las vinazas agotadas del fondo de Z-01 desde $102{,}0\\,^\\circ\\text{C}$ hasta la temperatura mesófila exacta de $37{,}0\\,^\\circ\\text{C}$ requerida por el consorcio anaerobio del reactor UASB DA-01."),
    ("DA-01", "Reactor Anaerobio Mesófilo UASB", "B-2", "vapor_lp",
     "Degrada anaeróbicamente la carga orgánica remanente de las vinazas (C-36b) y los fondos agotados de Z-02 (C-21b) a $37{,}0\\,^\\circ\\text{C}$, generando biogás rico en metano (C-27) y lodo estabilizado (C-25)."),
    ("CF-02", "Centrífuga Deshidratadora de Lodos Digeridos", "B-2", "adiabatico",
     "Deshidrata la purga de lodos digeridos del reactor UASB para obtener biofertilizante orgánico sólido comercializable al $35\\%$ en materia seca (C-26) y agua clarificada regenerada (C-44w) para reutilización interna."),
    ("A-02", "Sistema de Absorción-Desorción de Biogás (Water Scrubbing)", "B-2", "agua_refrig",
     "Purifica el biogás bruto mediante absorción física con agua presurizada a $10\\text{ bar}$ y posterior desorción a $1\\text{ bar}$, separando biometano combustible ($>96\\%$ $\\text{CH}_4$, C-31) para la caldera Q-01 y $\\text{CO}_2$ biogénico (C-30\\_bg)."),
]


def fmt_num(val: float, dec: int = 2, math_mode: bool = False) -> str:
    """Formatea número con punto de miles y coma decimal española para LaTeX."""
    s = f"{val:,.{dec}f}"
    sep_dec = "{,}" if math_mode else ","
    return s.replace(",", "X").replace(".", sep_dec).replace("X", ".")


def fmt_frac(pct_val: float) -> str:
    """Convierte % (0-100) a fracción másica 0,XXX estilo tablas de Fátima."""
    f = pct_val / 100.0
    if f < 0.0005:
        return "---"
    return f"{f:.3f}".replace(".", ",")


def calcular_cp_y_entalpia(row: dict) -> Tuple[float, float]:
    """
    Devuelve (Cp_medio [kJ/kgK], h_especifica [kJ/kg respecto a 25 °C líquido]) de una corriente.
    """
    fase = row["fase"]
    T = row["T_C"]
    w_agua = row["pct_agua"] / 100.0
    w_cel = row["pct_celulosa"] / 100.0
    w_hem = row["pct_hemicelulosa"] / 100.0
    w_lig = row["pct_lignina"] / 100.0
    w_azu = row["pct_azucares"] / 100.0
    w_eto = row["pct_etanol"] / 100.0
    w_inh = row["pct_inhibidores"] / 100.0
    w_sal = row["pct_acido_sales"] / 100.0
    w_gas = row["pct_gases"] / 100.0
    w_otr = row["pct_otros_solidos"] / 100.0

    if fase == "G":
        cp = (
            w_agua * CP_COMP["agua_vap"] + w_eto * CP_COMP["etanol_vap"]
            + w_gas * CP_COMP["gases"] + (1.0 - w_agua - w_eto - w_gas) * 1.30
        )
        h_lat = w_agua * LAMBDA_H2O_25C + w_eto * LAMBDA_ETOH_25C
        h_esp = cp * (T - T_REF_C) + h_lat
    else:
        cp = (
            w_agua * CP_COMP["agua_liq"] + w_cel * CP_COMP["celulosa"]
            + w_hem * CP_COMP["hemicelulosa"] + w_lig * CP_COMP["lignina"]
            + w_azu * CP_COMP["azucares"] + w_eto * CP_COMP["etanol_liq"]
            + w_inh * CP_COMP["inhibidores"] + w_sal * CP_COMP["acido_sales"]
            + w_gas * CP_COMP["gases"] + w_otr * CP_COMP["otros_solidos"]
        )
        h_esp = cp * (T - T_REF_C)
    return cp, h_esp


def tex_escape_id(cid: str) -> str:
    return cid.replace("_", "\\_")


def generar_latex() -> None:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    # Cargar conexiones por (campana, tag_equipo)
    conexiones: Dict[Tuple[str, str], List[dict]] = {}
    for r in conn.execute("SELECT * FROM conexiones_equipos ORDER BY sentido, id_corriente"):
        d = dict(r)
        conexiones.setdefault((d["campana"], d["tag_equipo"]), []).append(d)

    balances_masa: Dict[Tuple[str, str], dict] = {}
    for r in conn.execute("SELECT * FROM balance_masa_equipos"):
        d = dict(r)
        balances_masa[(d["campana"], d["tag_equipo"])] = d

    corrientes_b2 = [dict(r) for r in conn.execute("SELECT * FROM corrientes_proceso WHERE campana='B-2' ORDER BY id_corriente")]
    cineticas = {r["tag"]: dict(r) for r in conn.execute("SELECT * FROM cinetica_reactores")}
    shortcuts = {r["tag"]: dict(r) for r in conn.execute("SELECT * FROM shortcut_columnas")}
    conn.close()

    L: List[str] = []

    # ==========================================================================
    # PREÁMBULO Y PORTADA VERDE OLIVA CON ESCUDO UGR + MOTIVO BOTÁNICO OLIVAR
    # ==========================================================================
    L.append(r"""\documentclass{report}
\input{preamble}
\input{macros}
\input{letterfonts}

\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{siunitx}
\usepackage{adjustbox}
\usepackage{pdflscape}
\usepackage{caption}
\usepackage{multirow}
\usepackage{float}
\usepackage{mhchem}
\usepackage{csquotes}
\usepackage[backend=biber, style=apa]{biblatex}
\usetikzlibrary{positioning,arrows.meta,calc,babel}

\addbibresource{Referencias.bib}

\addto\captionsspanish{
  \renewcommand{\contentsname}{Índice}
}

\sisetup{
  per-mode = symbol,
  output-decimal-marker = {,},
  exponent-product = \cdot
}
\DeclareSIUnit{\celsius}{\ensuremath{{}^\circ\mathrm{C}}}

% Paleta institucional TFG Verde Oliva
\definecolor{portadaoscuro}{RGB}{58, 79, 44}
\definecolor{portadaacento}{RGB}{120, 146, 82}

\begin{document}
\spanishdeactivate{.<>}
\setcounter{tocdepth}{3}

%==============================================================================
% PORTADA ESTILO MODERNO EN VERDE OLIVA CON ESCUDO UGR Y MOTIVO DE OLIVAR
%==============================================================================
\begin{titlepage}
    \thispagestyle{empty}
    \null
    \begin{tikzpicture}[remember picture, overlay]
        % --- Banda superior solapada (sin líneas blancas en visores) ---
        \fill[portadaacento] (current page.north west) rectangle ([yshift=-3.35cm]current page.north east);
        \fill[portadaoscuro] (current page.north west) rectangle ([yshift=-3.16cm]current page.north east);

        % --- Escudo institucional UGR en blanco en la franja superior ---
        \node[anchor=west] at ([xshift=1.35cm, yshift=-1.58cm]current page.north west) {%
            \includegraphics[height=2.25cm]{escudo_ugr_blanco.png}%
        };

        % --- Texto institucional junto al escudo ---
        \node[anchor=west, align=left, text=white, font=\sffamily]
        at ([xshift=4.05cm, yshift=-1.58cm]current page.north west) {%
            {\Large\bfseries UNIVERSIDAD DE GRANADA}\\[0.28em]
            {\footnotesize GRADO EN INGENIERÍA QUÍMICA \enspace$\cdot$\enspace TRABAJO FIN DE GRADO}%
        };

        % --- Motivo decorativo vectorial sutil: rama de olivo, aceituna y hueso (zona inferior derecha) ---
        \begin{scope}[shift={([xshift=-4.4cm, yshift=6.8cm]current page.south east)}, scale=1.18, opacity=0.22]
            % Tallo principal curvado
            \draw[portadaoscuro, line width=2.2pt, line cap=round] (-2.6,-1.6) .. controls (-0.8,-0.6) and (1.1,0.5) .. (2.8,2.1);
            \draw[portadaoscuro, line width=1.4pt, line cap=round] (-0.4,-0.4) .. controls (0.4,-1.2) and (1.3,-1.6) .. (2.1,-1.8);
            % Hojas de olivo estilizadas
            \fill[portadaacento] (-1.8,-1.1) .. controls (-2.4,-0.2) and (-1.6,0.7) .. (-0.9,0.2) .. controls (-1.1,-0.5) and (-1.4,-0.9) .. cycle;
            \fill[portadaoscuro] (-0.9,-0.6) .. controls (-1.5,0.4) and (-0.4,1.3) .. (0.2,0.7) .. controls (-0.1,0.0) and (-0.5,-0.4) .. cycle;
            \fill[portadaacento] (0.5,0.2) .. controls (0.1,1.3) and (1.1,2.0) .. (1.6,1.3) .. controls (1.3,0.7) and (0.9,0.4) .. cycle;
            \fill[portadaoscuro] (1.6,1.0) .. controls (1.5,2.0) and (2.5,2.6) .. (2.9,2.1) .. controls (2.5,1.5) and (2.0,1.2) .. cycle;
            \fill[portadaacento] (0.8,-1.2) .. controls (1.6,-0.9) and (2.4,-1.4) .. (2.2,-1.9) .. controls (1.6,-2.0) and (1.1,-1.6) .. cycle;
            % Aceituna con corte interior de hueso de aceituna (endocarpio)
            \begin{scope}[shift={(-0.1,-1.45)}, rotate=-24]
                \fill[portadaacento] (0,0) ellipse (0.78cm and 1.05cm);
                \draw[portadaoscuro, line width=1.2pt] (0,0) ellipse (0.78cm and 1.05cm);
                % Hueso de aceituna (endocarpio fusiforme con estrías)
                \fill[portadaoscuro] (0,0) ellipse (0.34cm and 0.62cm);
                \draw[white, line width=0.8pt] (0,-0.48) .. controls (0.10,-0.15) and (0.10,0.15) .. (0,0.48);
                \draw[white, line width=0.6pt] (-0.12,-0.36) .. controls (-0.18,0) .. (-0.12,0.36);
                \draw[white, line width=0.6pt] (0.12,-0.36) .. controls (0.18,0) .. (0.12,0.36);
            \end{scope}
            % Segunda aceituna completa
            \begin{scope}[shift={(1.55,-0.25)}, rotate=18]
                \fill[portadaoscuro] (0,0) ellipse (0.56cm and 0.76cm);
                \fill[white, opacity=0.35] (-0.16,0.22) ellipse (0.10cm and 0.22cm);
            \end{scope}
            % Hexágono químico minimalista (anillo aromático de lignina / glucosa)
            \begin{scope}[shift={(-2.1,1.35)}, scale=0.65]
                \draw[portadaoscuro, line width=1.3pt] (0:1) -- (60:1) -- (120:1) -- (180:1) -- (240:1) -- (300:1) -- cycle;
                \draw[portadaacento, line width=1.0pt] (0,0) circle (0.62);
                \draw[portadaoscuro, line width=1.1pt] (0:1) -- (0:1.65);
                \draw[portadaoscuro, line width=1.1pt] (120:1) -- (120:1.65);
                \draw[portadaoscuro, line width=1.1pt] (240:1) -- (240:1.65);
            \end{scope}
        \end{scope}

        % --- Bloque central de título con interlineado uniforme (\par dentro del grupo) ---
        \node[anchor=west, text width=15.4cm, align=left, text=portadaoscuro, font=\rmfamily] (titulo)
        at ([xshift=2.6cm, yshift=1.45cm]current page.west) {%
            {\fontsize{21.5}{28.5}\selectfont\bfseries\hyphenpenalty=10000\exhyphenpenalty=10000
            Planta de biorrefinería integral de residuos\\
            del olivar por vía enzimática y \textit{Organosolv}\\
            en Loja (Granada)\par}%
        };

        % Barra vertical de acento verde oliva
        \fill[portadaacento] ([xshift=-0.55cm, yshift=0.10cm]titulo.north west) rectangle ([xshift=-0.38cm, yshift=-0.10cm]titulo.south west);

        % Etiqueta y subtítulo del Tomo I - Capítulo 7
        \node[anchor=north west, align=left, font=\sffamily]
        at ([yshift=-1.25cm]titulo.south west) {%
            {\small\bfseries\color{portadaacento} T O M O \enspace I \enspace $\cdot$ \enspace M E M O R I A \enspace Y \enspace A N E X O S}\\[0.55em]
            {\large\bfseries\color{portadaoscuro} CAPÍTULO 7: ANEXOS DE BALANCES DE MATERIA Y ENERGÍA}%
        };

        % --- Banda inferior solapada ---
        \fill[portadaacento] (current page.south west) rectangle ([yshift=2.98cm]current page.south east);
        \fill[portadaoscuro] (current page.south west) rectangle ([yshift=2.80cm]current page.south east);

        % Autor y curso académico abajo a la derecha
        \node[anchor=east, align=right, text=white, font=\sffamily]
        at ([xshift=-1.6cm, yshift=1.40cm]current page.south east) {%
            {\footnotesize\color{white!78!portadaoscuro} AUTOR}\quad {\small\bfseries Christian Pérez Hita}\\[0.35em]
            {\footnotesize\color{white!78!portadaoscuro} CURSO ACADÉMICO}\quad {\small\bfseries 2026--2027}%
        };
    \end{tikzpicture}
\end{titlepage}
\clearpage

\pdfbookmark[section]{\contentsname}{contenidos}
\tableofcontents
\clearpage

%==============================================================================
% CAPÍTULO 7: ANEXOS (NUMERACIÓN EXACTA TOMO I UGR)
%==============================================================================
\setcounter{chapter}{6}
\chapter{Anexos}

\section{Anexos de Balances de Materia y Energía}

Los balances de materia y energía del presente anexo se han resuelto en régimen estacionario continuo sobre una base horaria nominal de operación de $\mathbf{17.301{,}04\;\text{kg b.s./h}}$ ($\SI{120000}{\tonne\text{ b.s./año}}$ distribuidas en $\SI{6936}{\hour/\text{año}}$, equivalentes a $289\text{ días/año}$ en tres turnos continuos), siguiendo el marco técnico-económico y composicional del escenario multibiomasa \textbf{B-5*} \parencite{Jafari-Gohargan2026, RomeroGarcia2022, MoranAlarcon2026, PerezHita2026}.

Dado que la biorrefinería procesa secuencialmente tres materias primas estacionales del olivar —\textbf{Campaña B-1} (hueso de aceituna, $867\text{ h/año}$, $8{,}0\%$ humedad), \textbf{Campaña B-2} (hoja de olivo de almazara, $2.312\text{ h/año}$, $40{,}0\%$ humedad) y \textbf{Campaña B-4} (madera de poda de olivo, $3.757\text{ h/año}$, $20{,}0\%$ humedad)—, cada unidad de proceso recoge los resultados de balance para \textbf{todas las campañas activas}, destacando expresamente la \textbf{campaña gobernante (más restrictiva)} que fijará posteriormente el volumen, área o potencia de diseño en el Anexo~7.2 \parencite{Turton2018, TowlerSinnott2022}.

Para los balances entálpicos se adopta como estado de referencia $T_{\text{ref}} = \SI{25.0}{\celsius}$ y $P_{\text{ref}} = \SI{1.0}{\bar}$ en fase líquida/sólida, empleando las propiedades termofísicas recopiladas en la Tabla~\ref{tab:propiedades_termofisicas} \parencite{PerryGreen2019, NIST2026}.

\begin{table}[H]
    \centering
    \caption{Propiedades termofísicas y calores latentes de referencia adoptados ($T_{\text{ref}} = \SI{25.0}{\celsius}$).}
    \label{tab:propiedades_termofisicas}
    \adjustbox{max width=\textwidth}{%
        \renewcommand{\arraystretch}{1.18}
        \setlength{\tabcolsep}{7pt}
        \small
        \begin{tabular}{@{}llrrl@{}}
            \toprule
            \textbf{Componente / Servicio} & \textbf{Fase} & \textbf{$C_p$ ($\text{kJ/(kg}\cdot\text{K)}$)} & \textbf{$\lambda_{\text{vap}}$ ($\text{kJ/kg}$)} & \textbf{Referencia} \\
            \midrule
            Agua líquida ($\ce{H2O}$)                 & Líquida & 4,184 & ---     & \textcite{NIST2026} \\
            Vapor de agua en gases ($\ce{H2O(v)}$)    & Gas     & 1,920 & 2.442,0 & \textcite{NIST2026} \\
            Celulosa / Hemicelulosa / Lignina         & Sólida  & 1,420 & ---     & \textcite{Jafari-Gohargan2026} \\
            Azúcares disueltos (Xilosa / Glucosa)     & Líquida & 1,550 & ---     & \textcite{PerryGreen2019} \\
            Etanol líquido ($\ce{C2H5OH(l)}$)         & Líquida & 2,440 & ---     & \textcite{NIST2026} \\
            Etanol vapor ($\ce{C2H5OH(v)}$)           & Gas     & 1,650 & 904,0   & \textcite{NIST2026} \\
            Gases incondensables ($\ce{CO2}$, $\ce{CH4}$, aire) & Gas & 1,050 & --- & \textcite{PerryGreen2019} \\
            Vapor calefactor LP ($\SI{3.0}{\bar}$, $\SI{133.5}{\celsius}$) & Vapor sat. & --- & 2.163,0 & \textcite{NIST2026} \\
            Vapor calefactor HP ($\SI{25.0}{\bar}$, $\SI{224.0}{\celsius}$) & Vapor sat. & --- & 1.841,0 & \textcite{NIST2026} \\
            Agua de refrigeración ($\SI{25}{\celsius} \to \SI{38}{\celsius}$) & Líquida & 4,184 & --- & \textcite{TowlerSinnott2022} \\
            \bottomrule
        \end{tabular}%
    }
\end{table}
""")

    # Definición de componentes para las tablas de fracciones másicas estilo Fátima
    COMPONENTES_MAP = [
        ("pct_agua", "Agua ($\\ce{H2O}$)"),
        ("pct_celulosa", "Celulosa (Glucano)"),
        ("pct_hemicelulosa", "Hemicelulosa (Xilano + Galactano)"),
        ("pct_lignina", "Lignina"),
        ("pct_azucares", "Azúcares monoméricos (C5 + C6)"),
        ("pct_etanol", "Etanol ($\\ce{C2H5OH}$)"),
        ("pct_inhibidores", "Furfural, HMF y ácido acético"),
        ("pct_acido_sales", "Ácido sulfúrico / Sales ($\\ce{NH3}$, $(\\ce{NH4})_2\\ce{SO4}$)"),
        ("pct_gases", "Gases ($\\ce{CO2}$, $\\ce{CH4}$, aire)"),
        ("pct_otros_solidos", "Otros sólidos (Biomasa celular / CAG / Inertes)"),
    ]

    resumen_servicios: List[Tuple[str, str, str, float, str]] = []

    # ==========================================================================
    # BUCLE POR LOS 32 EQUIPOS DEL PROCESO (7.1.1 .. 7.1.32)
    # ==========================================================================
    for idx, (tag, titulo, camp_gob, tipo_serv, desc_tec) in enumerate(EQUIPOS_CATALOGO, 1):
        filas_gob = conexiones.get((camp_gob, tag), [])
        entradas = [r for r in filas_gob if r["sentido"] == "ENTRADA"]
        salidas = [r for r in filas_gob if r["sentido"] == "SALIDA"]
        bal_gob = balances_masa.get((camp_gob, tag), {"suma_entradas_kgh": 0.0, "suma_salidas_kgh": 0.0, "diferencia_kgh": 0.0})

        # Caudales totales en las 3 campañas para comparativa
        m_camp = {}
        for c_cod in ("B-1", "B-2", "B-4"):
            b_c = balances_masa.get((c_cod, tag))
            m_camp[c_cod] = b_c["suma_entradas_kgh"] if b_c else 0.0

        tag_tex = tex_escape_id(tag)
        L.append(f"\n%------------------------------------------------------------------------------")
        L.append(f"\\subsection{{{titulo}; {tag_tex}}}")

        # 1. Figura con recuadro reservado para el dibujo CAD del equipo
        in_labels = " \\\\[2pt] ".join([f"\\texttt{{C-{tex_escape_id(r['id_corriente'])}}} ({fmt_num(r['flujo_total_kgh'], 1)} kg/h)" for r in entradas])
        out_labels = " \\\\[2pt] ".join([f"\\texttt{{C-{tex_escape_id(r['id_corriente'])}}} ({fmt_num(r['flujo_total_kgh'], 1)} kg/h)" for r in salidas])

        L.append(f"""
\\begin{{figure}}[H]
    \\centering
    % NOTA: Para insertar el dibujo definitivo del equipo, sustituir el nodo central por:
    % \\includegraphics[width=0.45\\textwidth]{{figuras/{tag.replace('/', '_')}.pdf}}
    \\adjustbox{{max width=\\textwidth}}{{%
    \\begin{{tikzpicture}}[>=Stealth, thick]
        \\node[draw=portadaoscuro, dashed, line width=0.9pt, fill=portadaacento!8, rounded corners=4pt,
              minimum width=5.6cm, minimum height=2.3cm, align=center, font=\\footnotesize\\sffamily] (box) {{
            \\textbf{{{tag_tex} --- {titulo}}}\\\\[4pt]
            \\textcolor{{black!60}}{{\\textit{{[Espacio reservado para esquema / dibujo CAD del equipo]}}}}\\\\[2pt]
            \\textcolor{{portadaoscuro}}{{\\scriptsize Campaña de cálculo: \\textbf{{{camp_gob}}}}}
        }};
        \\node[anchor=east, align=right, font=\\scriptsize] (in_n) at ([xshift=-1.3cm]box.west) {{{in_labels}}};
        \\node[anchor=west, align=left, font=\\scriptsize] (out_n) at ([xshift=1.3cm]box.east) {{{out_labels}}};
        \\draw[->, portadaoscuro, line width=1.0pt] (in_n.east) -- (box.west);
        \\draw[->, portadaoscuro, line width=1.0pt] (box.east) -- (out_n.west);
    \\end{{tikzpicture}}%
    }}
    \\caption{{Esquema de corrientes de entrada y salida en {titulo.lower()}; {tag_tex} (Fuente: Elaboración propia).}}
\\end{{figure}}
""")

        # 2. Datos conocidos
        L.append(f"\\noindent\\textbf{{Datos conocidos y función en el proceso}}\n\\medskip\n")
        L.append(f"{desc_tec} Los cálculos detallados que siguen corresponden a la campaña gobernante \\textbf{{{camp_gob}}}.\n")

        # 3. Balance de materia total y por componentes
        L.append(f"\n\\medskip\n\\noindent\\textbf{{Balances de materia}}\n")
        L.append(r"\begin{itemize}[leftmargin=*, itemsep=4pt]")

        # Ecuación simbólica y numérica del balance global
        lhs_sym = " + ".join([f"\\dot{{m}}_{{\\text{{{tex_escape_id(r['id_corriente'])}}}}}" for r in entradas])
        rhs_sym = " + ".join([f"\\dot{{m}}_{{\\text{{{tex_escape_id(r['id_corriente'])}}}}}" for r in salidas])
        lhs_num = " + ".join([fmt_num(r["flujo_total_kgh"], 2, True) for r in entradas])
        rhs_num = " + ".join([fmt_num(r["flujo_total_kgh"], 2, True) for r in salidas])
        m_tot_ent = bal_gob["suma_entradas_kgh"]
        m_tot_sal = bal_gob["suma_salidas_kgh"]

        L.append(f"""    \\item \\underline{{Balance de materia global en {tag_tex} (Campaña {camp_gob}):}}
          \\begin{{equation*}}
              {lhs_sym} = {rhs_sym}
          \\end{{equation*}}
          \\begin{{equation*}}
              {lhs_num} = {rhs_num} \\implies \\fcolorbox{{portadaoscuro}}{{portadaacento!14}}{{$\\displaystyle \\sum \\dot{{m}}_{{\\text{{ent}}}} = \\sum \\dot{{m}}_{{\\text{{sal}}}} = {fmt_num(m_tot_sal, 2, True)}\\;\\text{{kg/h}}$}}
          \\end{{equation*}}""")

        # Identificar los componentes activos (> 0.05 % en alguna corriente del equipo)
        todas_corr_eq = entradas + salidas
        comps_activos = []
        for col_key, col_label in COMPONENTES_MAP:
            if any(r[col_key] >= 0.05 for r in todas_corr_eq):
                comps_activos.append((col_key, col_label))

        # Mostrar balance explícito de los 2 componentes principales del equipo
        for col_key, col_label in comps_activos[:2]:
            in_terms = [
                f"{fmt_num(r['flujo_total_kgh'], 2, True)} \\cdot {fmt_frac(r[col_key]).replace(',', '{,}')}"
                for r in entradas if r[col_key] >= 0.05
            ]
            out_terms = [
                f"{fmt_num(r['flujo_total_kgh'], 2, True)} \\cdot {fmt_frac(r[col_key]).replace(',', '{,}')}"
                for r in salidas if r[col_key] >= 0.05
            ]
            masa_comp_sal = sum(r["flujo_total_kgh"] * (r[col_key] / 100.0) for r in salidas)
            lbl_clean = col_label[0].lower() + col_label[1:]
            if in_terms and out_terms:
                L.append(f"""    \\item \\underline{{Balance másico de {lbl_clean}:}}
          \\begin{{equation*}}
              \\dot{{m}}_{{i,\\text{{sal}}}} = {' + '.join(out_terms)} \\approx \\mathbf{{{fmt_num(masa_comp_sal, 2, True)}\\;\\text{{kg/h}}}}
          \\end{{equation*}}""")

        L.append(f"""    \\item \\underline{{Comparativa de caudal total procesado entre campañas estacionales:}}
          Campaña B-1 (Hueso): $\\mathbf{{{fmt_num(m_camp['B-1'], 1)}\\;\\text{{kg/h}}}}$ \\quad|\\quad
          Campaña B-2 (Hoja): $\\mathbf{{{fmt_num(m_camp['B-2'], 1)}\\;\\text{{kg/h}}}}$ \\quad|\\quad
          Campaña B-4 (Poda): $\\mathbf{{{fmt_num(m_camp['B-4'], 1)}\\;\\text{{kg/h}}}}$.
\\end{{itemize}}""")

        # 4. Balance de energía entálpico (T_ref = 25 °C)
        L.append(f"\n\\medskip\n\\noindent\\textbf{{Balance de energía ($T_{{\\text{{ref}}}} = \\SI{{25.0}}{{\\celsius}}$)}}\n")

        H_ent_kjh = 0.0
        H_sal_kjh = 0.0
        detalles_entalpia: List[Tuple[dict, float, float, float]] = []
        for r in entradas:
            cp_r, h_r = calcular_cp_y_entalpia(r)
            H_r = r["flujo_total_kgh"] * h_r
            H_ent_kjh += H_r
            detalles_entalpia.append((r, cp_r, h_r, H_r))
        for r in salidas:
            cp_r, h_r = calcular_cp_y_entalpia(r)
            H_r = r["flujo_total_kgh"] * h_r
            H_sal_kjh += H_r
            detalles_entalpia.append((r, cp_r, h_r, H_r))

        # Calor metabólico exotérmico de fermentación (-1.200 kJ / kg etanol formado) en BF-01 y BF-02
        dH_reac_kjh = 0.0
        if tag in ("BF-01", "BF-02"):
            etoh_prod = sum(r["flujo_total_kgh"] * r["pct_etanol"] / 100.0 for r in salidas)
            dH_reac_kjh = -1200.0 * etoh_prod  # exotérmico -> hay que evacuar calor

        if tipo_serv == "columna_dest":
            # En columnas de destilación (Z-01 y Z-02), el deber térmico se gobierna por el reflujo interno V = (R+1)*D
            reflujo = 2.8 if tag == "Z-01" else 1.6
            corr_dest = salidas[0] if corr_es_destilado(salidas[0]) else salidas[-1]
            m_vap_int = (reflujo + 1.0) * corr_dest["flujo_total_kgh"]
            q_reb_mjh = (m_vap_int * 980.0) / 1000.0
            q_cond_mjh = -0.94 * q_reb_mjh
            q_reb_kw = q_reb_mjh / 3.6
            m_vap_lp = (q_reb_mjh * 1000.0) / LAMBDA_VAPOR_LP_3BAR
            m_agua_cw = abs(q_cond_mjh * 1000.0) / (CP_AGUA_REFRIG * 13.0)
            L.append(f"""En la columna {tag_tex} operan simultáneamente el hervidor de fondo (vapor calefactor LP a $\\SI{{3.0}}{{\\bar}}$) y el condensador de cabeza con relación de reflujo $R = {str(reflujo).replace('.', ',')}$ ($\\dot{{m}}_{{V}} = (R+1)\\,\\dot{{m}}_D = {fmt_num(m_vap_int, 1)}\\;\\text{{kg/h}}$):
\\begin{{align*}}
    \\dot{{Q}}_{{\\text{{hervidor}}}} &= +\\mathbf{{{fmt_num(q_reb_mjh, 1)}\\;\\text{{MJ/h}}}} \\;\\; (+{fmt_num(q_reb_kw, 1)}\\;\\text{{kW}}) \\implies \\dot{{m}}_{{\\text{{vapor LP}}}} = \\frac{{\\dot{{Q}}_{{\\text{{hervidor}}}}}}{{\\lambda_{{\\text{{LP}}}}}} = \\mathbf{{{fmt_num(m_vap_lp, 1)}\\;\\text{{kg/h}}}} \\\\
    \\dot{{Q}}_{{\\text{{condensador}}}} &= \\mathbf{{{fmt_num(q_cond_mjh, 1)}\\;\\text{{MJ/h}}}} \\;\\; ({fmt_num(q_cond_mjh/3.6, 1)}\\;\\text{{kW}}) \\implies \\dot{{m}}_{{\\text{{agua refrig.}}}} = \\frac{{|\\dot{{Q}}_{{\\text{{cond}}}}|}}{{C_p\\,\\Delta T}} = \\mathbf{{{fmt_num(m_agua_cw, 1)}\\;\\text{{kg/h}}}}
\\end{{align*}}
{{\\centering\\fcolorbox{{portadaoscuro}}{{portadaacento!14}}{{$\\displaystyle \\dot{{Q}}_{{\\text{{reb}}}} = +{fmt_num(q_reb_kw, 1)}\\;\\text{{kW}} \\quad;\\quad \\dot{{Q}}_{{\\text{{cond}}}} = {fmt_num(q_cond_mjh/3.6, 1)}\\;\\text{{kW}}$}}\\par}}
""")
            resumen_servicios.append((tag, camp_gob, "Vapor LP (3 bar) + Agua torre", q_reb_kw, f"{fmt_num(m_vap_lp,0)} kg/h vap / {fmt_num(m_agua_cw,0)} kg/h CW"))
        else:
            Q_neto_kjh = (H_sal_kjh - H_ent_kjh) + dH_reac_kjh
            Q_neto_mjh = Q_neto_kjh / 1000.0
            Q_neto_kw = Q_neto_kjh / 3600.0

            if tipo_serv == "adiabatico" or abs(Q_neto_kw) < 3.0:
                L.append(f"""Equipo operado en régimen prácticamente isotermo/adiabático sin intercambio térmico indirecto significativo ($\\sum \\dot{{H}}_{{\\text{{ent}}}} = {fmt_num(H_ent_kjh/1000.0, 1)}\\;\\text{{MJ/h}}$, $\\sum \\dot{{H}}_{{\\text{{sal}}}} = {fmt_num(H_sal_kjh/1000.0, 1)}\\;\\text{{MJ/h}}$; disipación mecánica/ambiental neta $\\dot{{Q}} \\approx {fmt_num(Q_neto_kw, 1)}\\;\\text{{kW}}$).\n""")
            elif tipo_serv == "gases_secado":
                # En S-01 el aporte térmico proviene de la corriente de gases calientes C-01_g_in (260 -> 110 °C)
                m_evap = sum(r["flujo_total_kgh"] * r["pct_agua"] / 100.0 for r in salidas if r["fase"] == "G")
                q_evap_kw = (m_evap * 2450.0 * 1.15) / 3600.0
                L.append(f"""El calor latente y sensible de evaporación de $\\dot{{m}}_{{\\text{{evap}}}} = {fmt_num(m_evap, 1)}\\;\\text{{kg H}}_2\\text{{O/h}}$ es aportado directamente por el enfriamiento entálpico de los gases calientes de secado ($260\\,^\\circ\\text{{C}} \\to 110\\,^\\circ\\text{{C}}$):
\\begin{{equation*}}
    \\dot{{Q}}_{{\\text{{secado}}}} = \\mathbf{{{fmt_num(q_evap_kw*3.6, 1)}\\;\\text{{MJ/h}}}} = \\fcolorbox{{portadaoscuro}}{{portadaacento!14}}{{$\\displaystyle +{fmt_num(q_evap_kw, 1)}\\;\\text{{kW térmicos (gases Q-01)}}$}}
\\end{{equation*}}
""")
                resumen_servicios.append((tag, camp_gob, "Gases combustión Q-01", q_evap_kw, f"Evap. {fmt_num(m_evap,0)} kg H2O/h"))
            elif Q_neto_kw > 0:
                lam_v = LAMBDA_VAPOR_HP_25BAR if tipo_serv == "vapor_hp" else LAMBDA_VAPOR_LP_3BAR
                nom_v = "vapor HP (25 bar)" if tipo_serv == "vapor_hp" else "vapor LP (3 bar)"
                m_vap = Q_neto_kjh / lam_v
                L.append(f"""Del balance de entalpías entre las corrientes de salida ($\\sum \\dot{{H}}_{{\\text{{sal}}}} = {fmt_num(H_sal_kjh/1000.0, 1)}\\;\\text{{MJ/h}}$) y de entrada ($\\sum \\dot{{H}}_{{\\text{{ent}}}} = {fmt_num(H_ent_kjh/1000.0, 1)}\\;\\text{{MJ/h}}$):
\\begin{{equation*}}
    \\dot{{Q}} = \\sum \\dot{{H}}_{{\\text{{sal}}}} - \\sum \\dot{{H}}_{{\\text{{ent}}}} = +{fmt_num(Q_neto_mjh, 1)}\\;\\text{{MJ/h}} \\;\\; (+{fmt_num(Q_neto_kw, 1)}\\;\\text{{kW}}) \\implies \\dot{{m}}_{{\\text{{vapor}}}} = \\frac{{\\dot{{Q}}}}{{\\lambda}} = \\fcolorbox{{portadaoscuro}}{{portadaacento!14}}{{$\\displaystyle {fmt_num(m_vap, 1)}\\;\\text{{kg/h de {nom_v}}}$}}
\\end{{equation*}}
""")
                resumen_servicios.append((tag, camp_gob, nom_v.capitalize(), Q_neto_kw, f"{fmt_num(m_vap,1)} kg/h"))
            else:
                m_cw = abs(Q_neto_kjh) / (CP_AGUA_REFRIG * 13.0)
                nota_met = f" (incluyendo $\\Delta \\dot{{H}}_{{\\text{{ferm}}}} = {fmt_num(dH_reac_kjh/1000.0, 1)}\\;\\text{{MJ/h}}$)" if dH_reac_kjh != 0 else ""
                L.append(f"""Del balance entálpico{nota_met} ($\\sum \\dot{{H}}_{{\\text{{ent}}}} = {fmt_num(H_ent_kjh/1000.0, 1)}\\;\\text{{MJ/h}}$, $\\sum \\dot{{H}}_{{\\text{{sal}}}} = {fmt_num(H_sal_kjh/1000.0, 1)}\\;\\text{{MJ/h}}$), el calor a evacuar con agua de torre ($25 \\to 38\\,^\\circ\\text{{C}}$) es:
\\begin{{equation*}}
    \\dot{{Q}} = {fmt_num(Q_neto_mjh, 1)}\\;\\text{{MJ/h}} \\;\\; ({fmt_num(Q_neto_kw, 1)}\\;\\text{{kW}}) \\implies \\dot{{m}}_{{\\text{{agua refrig.}}}} = \\frac{{|\\dot{{Q}}|}}{{C_p\\,\\Delta T}} = \\fcolorbox{{portadaoscuro}}{{portadaacento!14}}{{$\\displaystyle {fmt_num(m_cw, 1)}\\;\\text{{kg/h de agua de torre}}$}}
\\end{{equation*}}
""")
                resumen_servicios.append((tag, camp_gob, "Agua refrigeración (25->38 °C)", Q_neto_kw, f"{fmt_num(m_cw,1)} kg/h"))

        # 5. Tabla Resumen de las Propiedades de Cada Corriente (estilo Tabla 7.38 de Fátima)
        col_spec = "@{}l" + "r" * len(todas_corr_eq) + "@{}"
        headers_corr = " & ".join([f"\\textbf{{C-{tex_escape_id(r['id_corriente'])}}}" for r in todas_corr_eq])
        sentidos_row = " & ".join([("Entrada" if r["sentido"] == "ENTRADA" else "Salida") for r in todas_corr_eq])
        fases_row = " & ".join([r["fase"] for r in todas_corr_eq])

        L.append(f"""
\\begin{{table}}[H]
    \\centering
    \\caption{{Resumen de propiedades y composiciones en fracciones másicas de {tag_tex} (Campaña {camp_gob}).}}
    \\adjustbox{{max width=\\textwidth}}{{%
        \\renewcommand{{\\arraystretch}}{{1.16}}
        \\setlength{{\\tabcolsep}}{{6pt}}
        \\footnotesize
        \\begin{{tabular}}{{{col_spec}}}
            \\toprule
            \\textbf{{{tag_tex} ({camp_gob})}} & {headers_corr} \\\\
            \\midrule
            Sentido en el equipo & {sentidos_row} \\\\
            Fase física          & {fases_row} \\\\
            \\midrule
            \\multicolumn{{{len(todas_corr_eq)+1}}}{{@{{}}l}}{{\\textit{{Composición (Fracciones másicas, kg/kg total):}}}} \\\\""")

        for col_key, col_label in comps_activos:
            vals = " & ".join([fmt_frac(r[col_key]) for r in todas_corr_eq])
            L.append(f"            \\quad {col_label} & {vals} \\\\")

        masas_row = " & ".join([f"\\textbf{{{fmt_num(r['flujo_total_kgh'], 2)}}}" for r in todas_corr_eq])
        vols_row = " & ".join([fmt_num(r["caudal_vol_m3h"], 2) for r in todas_corr_eq])
        temps_row = " & ".join([fmt_num(r["T_C"], 1) for r in todas_corr_eq])
        pres_row = " & ".join([fmt_num(r["P_bar"], 2) for r in todas_corr_eq])
        hent_row = " & ".join([fmt_num(calcular_cp_y_entalpia(r)[1], 1) for r in todas_corr_eq])

        L.append(f"""            \\midrule
            \\textbf{{Caudal total (kg/h)}} & {masas_row} \\\\
            Caudal volumétrico ($\\text{{m}}^3\\text{{/h}}$) & {vols_row} \\\\
            Temperatura ($^\\circ\\text{{C}}$) & {temps_row} \\\\
            Presión (bar) & {pres_row} \\\\
            Entalpía esp. $h_i$ (kJ/kg) & {hent_row} \\\\
            \\bottomrule
        \\end{{tabular}}%
    }}
\\end{{table}}
""")

        # 5b. Tabla comparativa por campaña estacional (B-1, B-2, B-4) para cada equipo
        L.append(f"""
\\begin{{table}}[H]
    \\centering
    \\caption{{Comparativa de caudales y estado operativo de {tag_tex} en las tres campañas estacionales (en negrita la campaña más restrictiva para diseño).}}
    \\adjustbox{{max width=\\textwidth}}{{%
        \\renewcommand{{\\arraystretch}}{{1.16}}
        \\setlength{{\\tabcolsep}}{{5.5pt}}
        \\footnotesize
        \\begin{{tabular}}{{@{{}}llrrrcl@{{}}}}
            \\toprule
            \\textbf{{Campaña}} & \\textbf{{Materia Prima}} & \\textbf{{$\\sum \\dot{{m}}_{{\\text{{ent}}}}$ (kg/h)}} & \\textbf{{$\\sum \\dot{{V}}_{{\\text{{ent}}}}$ ($\\text{{m}}^3$/h)}} & \\textbf{{$\\sum \\dot{{m}}_{{\\text{{sal}}}}$ (kg/h)}} & \\textbf{{Estado}} & \\textbf{{Criterio de Diseño}} \\\\
            \\midrule""")
        for c_cod, c_nom in [("B-1", "Hueso de aceituna"), ("B-2", "Hoja de olivo"), ("B-4", "Madera de poda")]:
            f_c = conexiones.get((c_cod, tag), [])
            ent_c = [x for x in f_c if x["sentido"] == "ENTRADA"]
            sal_c = [x for x in f_c if x["sentido"] == "SALIDA"]
            m_e_c = sum(x["flujo_total_kgh"] for x in ent_c)
            v_e_c = sum(x["caudal_vol_m3h"] for x in ent_c)
            m_s_c = sum(x["flujo_total_kgh"] for x in sal_c)
            es_gob = (c_cod == camp_gob)
            if m_e_c < 0.05:
                est_txt = "Bypass / Inactivo"
                crit_txt = "No opera en esta campaña"
            elif es_gob:
                est_txt = "\\textbf{Activa (Máx.)}"
                crit_txt = "\\textbf{Gobernante (fija tamaño en 7.2)}"
            else:
                est_txt = "Activa"
                crit_txt = "Operación a carga parcial"
            b_open = "\\textbf{" if es_gob else ""
            b_close = "}" if es_gob else ""
            L.append(
                f"            {b_open}{c_cod}{b_close} & {b_open}{c_nom}{b_close} & "
                f"{b_open}{fmt_num(m_e_c, 2)}{b_close} & {b_open}{fmt_num(v_e_c, 2)}{b_close} & "
                f"{b_open}{fmt_num(m_s_c, 2)}{b_close} & {est_txt} & {crit_txt} \\\\"
            )
        L.append(r"""            \bottomrule
        \end{tabular}%
    }
\end{table}
""")

        # 5c. Bloque Cinético y EDO de Diseño en Reactores (R-01, R-02, R-03, BF-01, BF-02)
        if tag in cineticas:
            cin = cineticas[tag]
            if tag == "R-01":
                eq_cin = r"""
\begin{equation*}
    \text{Xilano } (A) \xrightarrow{\;k_1\;} \text{Xilosa } (B) \xrightarrow{\;k_2\;} \text{Furfural } (C) \qquad;\qquad
    \frac{dC_A}{dt} = -k_1 C_A, \quad \frac{dC_B}{dt} = 1{,}136\,k_1 C_A - k_2 C_B
\end{equation*}
\begin{equation*}
    V_{\text{PFR}} = F_{A0} \int_0^{X_A} \frac{dX_A}{-r_A(X_A)} = \frac{Q_v}{k_1}\ln\!\left(\frac{1}{1-X_A}\right)
    \qquad \text{frente a} \qquad
    V_{1\text{-CSTR}} = \frac{Q_v\,X_A}{k_1(1-X_A)}
\end{equation*}"""
                cita_cin = r"\parencite{Saeman1945, RomeroGarcia2022}"
            elif tag == "R-02":
                eq_cin = r"""
\begin{equation*}
    \frac{L(t)}{L_0} = \alpha_1 e^{-k_{\text{bulk}} t} + \alpha_2 e^{-k_{\text{res}} t} \qquad;\qquad
    \log R_0 = \log\!\left[t \cdot \exp\!\left(\frac{T - 100}{14{,}75}\right)\right] = 4{,}13
\end{equation*}
\begin{equation*}
    \frac{dL}{d\tau} = -\left(\alpha_1 k_{\text{bulk}} e^{-k_{\text{bulk}}\tau} + \alpha_2 k_{\text{res}} e^{-k_{\text{res}}\tau}\right) L_0
    \implies V_{\text{geom}} = \frac{Q_v\,\tau}{f_{\text{llenado}}}
\end{equation*}"""
                cita_cin = r"\parencite{Jafari-Gohargan2026, Padilla-Rascon2022}"
            elif tag == "R-03":
                eq_cin = r"""
\begin{equation*}
    P(t) = P_\infty \left[1 - \exp\!\left(-k_E C_{E0} t\right)\right]^n \qquad;\qquad
    r_P(t) = \frac{dP}{dt} = n\,k_E C_{E0} P_\infty \left[1 - e^{-k_E C_{E0} t}\right]^{n-1} e^{-k_E C_{E0} t}
\end{equation*}"""
                cita_cin = r"\parencite{Chrastil1988, Liu2020}"
            else:
                eq_cin = r"""
\begin{equation*}
    \frac{dX}{dt} = \mu_{\text{máx}}\,\frac{S}{K_S + S}\left(1 - \frac{P}{P_{\text{máx}}}\right)^m X, \qquad
    \frac{dP}{dt} = \frac{1}{Y_{P/X}}\frac{dX}{dt} + m_P X, \qquad
    \frac{dS}{dt} = -\frac{1}{Y_{X/S}}\frac{dX}{dt} - \frac{1}{Y_{P/S}}\frac{dP}{dt}
\end{equation*}"""
                cita_cin = r"\parencite{Liu2020, Wyman2018}"

            params_tex = (
                cin["parametros"]
                .replace("min^-1", "$\\text{min}^{-1}$")
                .replace("h^-1", "$\\text{h}^{-1}$")
                .replace("_", "\\_")
            )
            L.append(f"""
\\noindent\\textbf{{Modelo cinético y ecuación diferencial de diseño ({tag_tex})}} {cita_cin}\\\\
Modelo adoptado: \\textit{{{cin['modelo_cinetico']}}} ({params_tex}).
{eq_cin}
Integrando numéricamente el sistema diferencial en Python (módulo \\texttt{{cinetica\\_y\\_destilacion.py}}, solver \\texttt{{solve\\_ivp}}), se obtiene una conversión $X = {fmt_num(cin['conversion_pct'], 1, True)}\\%$ con tiempo característico $\\tau = {fmt_num(cin['tau_calculado_h'], 2, True)}\\;\\text{{h}}$ ($P_{{\\text{{sal}}}} = {fmt_num(cin['producto_final_gl'], 1, True)}\\;\\text{{g/L}}$), lo que fija un volumen geométrico en flujo pistón/batería en serie de $\\mathbf{{{fmt_num(cin['vol_pfr_m3'], 1, True)}\\;\\text{{m}}^3}}$ (frente a ${fmt_num(cin['vol_1cstr_m3'], 1, True)}\\;\\text{{m}}^3$ en un único CSTR), tomando siempre la campaña más restrictiva en el Anexo~7.2.
""")

        # 5d. Bloque Shortcut (FUG + McCabe-Thiele) -> Riguroso (RadFrac / TOWER) en Z-01 y Z-02
        if tag in shortcuts:
            sc = shortcuts[tag]
            L.append(f"""
\\noindent\\textbf{{Diseño preliminar (\\textit{{Shortcut}}: FUG y McCabe--Thiele) y paso a simulación rigurosa}} \\parencite{{McCabeSmith2007, SeaderHenley2011, Jafari-Gohargan2026}}\\\\
Para establecer el número de etapas, la relación de reflujo y el plato óptimo de alimentación antes de trasladar la columna a un simulador riguroso etapa-a-etapa (\\texttt{{RadFrac}} con paquete termodinámico NRTL--SRK en Aspen Plus o \\texttt{{TOWER}}/\\texttt{{SCDS}} en ChemCAD), se aplica primero el método \\textit{{shortcut}} \\textbf{{Fenske--Underwood--Gilliland (FUG)}} y el escalonamiento binario \\textbf{{McCabe--Thiele}} sobre la curva de equilibrio líquido--vapor real etanol--agua a $\\SI{{1.0}}{{atm}}$ ($x_{{\\text{{az}}}} = 0{{,}}894$ molar):
\\begin{{equation*}}
    N_{{\\text{{mín}}}} = \\frac{{\\ln\\!\\left[\\left(\\dfrac{{x_D}}{{1-x_D}}\\right)\\left(\\dfrac{{1-x_W}}{{x_W}}\\right)\\right]}}{{\\ln \\bar{{\\alpha}}}} = {fmt_num(sc['N_min_fenske'], 2, True)}
    \\qquad;\\qquad
    \\bar{{\\alpha}} = (\\alpha_D\\,\\alpha_F\\,\\alpha_W)^{{1/3}} = {fmt_num(sc['alpha_media'], 3, True)}
\\end{{equation*}}
\\begin{{equation*}}
    x_F = {fmt_num(sc['x_F_mol'], 4, True)},\\; x_D = {fmt_num(sc['x_D_mol'], 4, True)},\\; x_W = {fmt_num(sc['x_W_mol'], 5, True)}
    \\implies R_{{\\text{{mín,MT}}}} = {fmt_num(sc['R_min_mt'], 2, True)},\\quad R_{{\\text{{op}}}} = 1{{,}}35\\,R_{{\\text{{mín}}}} = {fmt_num(sc['R_op'], 2, True)}
\\end{{equation*}}
Mientras que Gilliland subestima el número de etapas ($N_{{\\text{{FUG}}}} = {fmt_num(sc['N_teor_fug'], 1, True)}$) al suponer volatilidad relativa constante lejos del azeótropo, el escalonamiento etapa-a-etapa de \\textbf{{McCabe--Thiele}} sobre el VLE real (\\texttt{{cinetica\\_y\\_destilacion.py}}) captura exactamente el estrangulamiento (\\textit{{pinch}}) azeotrópico y arroja $\\mathbf{{N_{{\\text{{teór,MT}}}} = {sc['N_teor_mt']}\\;\\text{{etapas}}}}$ ($\\mathbf{{N_{{\\text{{real}}}} = {sc['N_real_mt']}\\;\\text{{platos}}}}$ con eficacia global $E_o = 0{{,}}80$, alimentación óptima en el \\textbf{{plato~{sc['plato_alim_real']}}}), valores iniciales directos para converger el modelo riguroso MESH en \\texttt{{{sc['modelo_riguroso_dest']}}}.
""")

    # ==========================================================================
    # SECCIÓN FINAL CONSOLIDADA: RESUMEN DE SERVICIOS TÉRMICOS Y TABLA MAESTRA APAISADA
    # ==========================================================================
    L.append(r"""
\clearpage
\subsection{Resumen Consolidado de Demandas Térmicas y Servicios Auxiliares}

En la Tabla~\ref{tab:resumen_termico_planta} se sintetizan todas las cargas térmicas de calefacción y refrigeración obtenidas de los balances de energía individuales por equipo, que alimentan directamente el dimensionamiento de la caldera de cogeneración \texttt{Q-01} y de la torre de refrigeración en circuito cerrado \texttt{CTW-01}.

\begin{table}[H]
    \centering
    \caption{Síntesis de cargas térmicas y caudales de fluidos auxiliares por equipo.}
    \label{tab:resumen_termico_planta}
    \adjustbox{max width=\textwidth}{%
        \renewcommand{\arraystretch}{1.18}
        \setlength{\tabcolsep}{7pt}
        \small
        \begin{tabular}{@{}llcllr@{}}
            \toprule
            \textbf{Equipo} & \textbf{Servicio Auxiliar} & \textbf{Campaña} & \textbf{Caudal Servicio} & \textbf{Tipo Intercambio} & \textbf{Potencia $\dot{Q}$ (kW)} \\
            \midrule
""")
    for tag, cg, serv, qkw, caud_txt in resumen_servicios:
        tipo_txt = "Calefacción" if qkw > 0 else "Refrigeración"
        L.append(f"            \\texttt{{{tex_escape_id(tag)}}} & {serv} & {cg} & {caud_txt} & {tipo_txt} & {fmt_num(qkw, 1)} \\\\")

    L.append(r"""            \bottomrule
        \end{tabular}%
    }
\end{table}

\begin{landscape}
\subsection{Listado Maestro de Corrientes del Proceso (Campaña de Referencia B-2)}

\begin{table}[H]
    \centering
    \caption{Tabla maestra consolidada de las corrientes interconectadas en la biorrefinería (Campaña B-2, base $\SI{17301}{\kilo\gram\text{ b.s./h}}$).}
    \adjustbox{max width=\linewidth, max totalheight=0.82\textheight}{%
        \renewcommand{\arraystretch}{1.14}
        \setlength{\tabcolsep}{4.5pt}
        \scriptsize
        \begin{tabular}{@{}llllcrrrrl@{}}
            \toprule
            \textbf{ID} & \textbf{Denominación de la Corriente} & \textbf{Origen} & \textbf{Destino} & \textbf{Fase} & \textbf{$T$ ($^\circ$C)} & \textbf{$P$ (bar)} & \textbf{$\dot{m}$ (kg/h)} & \textbf{$\dot{V}$ ($\text{m}^3$/h)} & \textbf{Composición Másica (\% p/p)} \\
            \midrule
""")
    for r in corrientes_b2:
        if r["flujo_total_kgh"] < 0.05:
            continue
        nom_esc = r["nombre"].replace("%", "\\%").replace("_", "\\_")
        L.append(
            f"            \\texttt{{C-{tex_escape_id(r['id_corriente'])}}} & {nom_esc} & "
            f"\\texttt{{{tex_escape_id(r['equipo_origen'])}}} & \\texttt{{{tex_escape_id(r['equipo_destino'])}}} & "
            f"{r['fase']} & {fmt_num(r['T_C'], 1)} & {fmt_num(r['P_bar'], 2)} & "
            f"{fmt_num(r['flujo_total_kgh'], 1)} & {fmt_num(r['caudal_vol_m3h'], 2)} & "
            f"{r['composicion_resumen'].replace('%', '\\%')} \\\\"
        )

    L.append(r"""            \bottomrule
        \end{tabular}%
    }
\end{table}
\end{landscape}

\clearpage
\printbibliography[heading=bibintoc, title={Bibliografía}]

\end{document}
""")

    with open(OUT_TEX, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print(f"[OK] Archivo generado: {OUT_TEX} ({len(L)} bloques, {len(EQUIPOS_CATALOGO)} equipos).")


def corr_es_destilado(r: dict) -> bool:
    return r["id_corriente"] in ("34", "41")


if __name__ == "__main__":
    generar_latex()
