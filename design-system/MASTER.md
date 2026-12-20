# Sistema de Diseño — Beige, Terracota y Carbón (`MASTER.md`)

> Fuente única de verdad para el portal web del TFG (`Organizacion-y-gestion-de-proyectos`) y la plataforma `tutor-resis`. Basado en la paleta editorial de *Gestión de Servicios Básicos en la Ingeniería del Proyecto* y en los criterios de limpieza visual (`unslop` / `UI UX Pro Max`).

---

## 1. Paleta de Colores (Dual: Modo Claro + Modo Oscuro)

### Modo Claro (Proyector / Lectura editorial)
| Token CSS | Hex | Uso |
| :--- | :--- | :--- |
| `--bg-page` | `#F4EFE6` | Fondo principal (papel cálido) |
| `--bg-surface` | `#FAF7F2` | Tarjetas y contenedores elevados |
| `--bg-subtle` | `#EAE1D3` | Superficies secundarias, inputs, bloques técnicos |
| `--border` | `#D8CCBA` | Bordes estructurales |
| `--border-strong` | `#BFB09A` | Bordes en hover / foco |
| `--ink-primary` | `#181615` | Títulos, encabezados y bloques carbón |
| `--ink-body` | `#332E2A` | Texto principal |
| `--ink-muted` | `#6E655C` | Subtítulos, etiquetas, metadatos |
| `--accent` | `#C2593F` | Terracota principal (CTA, enlaces, resaltado) |
| `--accent-hover` | `#A64730` | Estado hover del acento |
| `--accent-soft` | `rgba(194, 89, 63, 0.10)` | Fondos suaves de estado activo |
| `--ok` | `#2E6F52` | Éxito / aprobado / PDF disponible |
| `--warn` | `#B4691E` | Avisos / notas técnicas |
| `--err` | `#B83B3B` | Errores / alertas críticas |

### Modo Oscuro (Pantallas / Estudio nocturno)
| Token CSS | Hex | Uso |
| :--- | :--- | :--- |
| `--bg-page` | `#141210` | Fondo principal carbón profundo |
| `--bg-surface` | `#1D1A17` | Tarjetas y paneles |
| `--bg-subtle` | `#27231F` | Inputs, cajas de código y diagramas |
| `--border` | `#38322C` | Bordes sutiles |
| `--border-strong` | `#524940` | Bordes en hover / foco |
| `--ink-primary` | `#F5F0E8` | Títulos (marfil cálido) |
| `--ink-body` | `#DDD5C9` | Texto principal |
| `--ink-muted` | `#A3988C` | Subtítulos y metadatos |
| `--accent` | `#DF7356` | Terracota luminoso (contraste AA sobre carbón) |
| `--accent-hover` | `#E98B72` | Estado hover |
| `--accent-soft` | `rgba(223, 115, 86, 0.14)` | Fondos suaves de estado activo |
| `--ok` | `#52B788` | Éxito / aprobado |
| `--warn` | `#E6A147` | Avisos |
| `--err` | `#E06C6C` | Errores |

---

## 2. Tipografía

* **Títulos y encabezados (`--font-display`):** `'Newsreader', Georgia, 'Times New Roman', serif` — carácter editorial y técnico, fiel al `Georgia` de la presentación original.
* **Interfaz y cuerpo (`--font-sans`):** `'Plus Jakarta Sans', 'Segoe UI', system-ui, sans-serif` — alta legibilidad en pantallas y móviles.
* **Fórmulas, códigos y valores (`--font-mono`):** `'JetBrains Mono', ui-monospace, SFMono-Regular, monospace` — alineación numérica (`font-variant-numeric: tabular-nums`).

---

## 3. Reglas de Componentes y Limpieza Visual

1. **Cero emojis como iconos:** usar exclusivamente SVGs inline de una sola familia (trazo `1.75px`, `stroke-linecap="round"`, `stroke-linejoin="round"`, `currentColor`).
2. **Sin degradados genéricos ni neones:** usar contrastes sólidos entre papel, crema, carbón y terracota.
3. **Movimiento con criterio:**
   * `tutor-resis`: sin efectos 3D; solo transiciones CSS sutiles (`150ms–200ms`).
   * Portal TFG: inclinación 3D táctil muy sutil (`<= 4°`) solo en tarjetas principales en escritorio, desactivada en pantallas táctiles y con `prefers-reduced-motion: reduce`.
4. **Responsive obligatorio en 4 puntos de ruptura:** `375px` (móvil), `768px` (tablet), `1024px` (portátil) y `1440px` (escritorio). Cero desbordamiento horizontal.
5. **Persistencia de tema:** botón de cambio Claro/Oscuro en cabecera guardado en `localStorage` (`theme-preference`) y respetando `prefers-color-scheme` en la primera visita.
