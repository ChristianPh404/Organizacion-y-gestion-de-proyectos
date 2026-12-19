"""
Inyecta un visor Markdown interactivo 100% offline dentro de graphify-out/graph.html
para previsualizar cualquier documento .md de TFG/wiki/ y navegar por vecinos y enlaces
sin salir del grafo.
"""
import glob
import json
import os

WIKI_DIR = r"F:\universidad\4º\proyectos\Organizacion y gestion de proyectos\TFG\wiki"
HTML_PATH = os.path.join(WIKI_DIR, "graphify-out", "graph.html")

MARKER_START = "<!-- WIKI_PREVIEW_ENHANCEMENT_START -->"
MARKER_END = "<!-- WIKI_PREVIEW_ENHANCEMENT_END -->"


def load_wiki_docs(wiki_dir: str) -> dict[str, str]:
    docs: dict[str, str] = {}
    for path in sorted(glob.glob(os.path.join(wiki_dir, "*.md"))):
        base = os.path.basename(path)
        with open(path, encoding="utf-8") as f:
            docs[base] = f.read()
    # Include Spanish scientific article summaries in wiki/articulos/*.md
    art_dir = os.path.join(wiki_dir, "articulos")
    if os.path.isdir(art_dir):
        for path in sorted(glob.glob(os.path.join(art_dir, "*.md"))):
            rel = "articulos/" + os.path.basename(path)
            with open(path, encoding="utf-8") as f:
                docs[rel] = f.read()
    # Also include GRAPH_REPORT.md if present
    rep = os.path.join(wiki_dir, "graphify-out", "GRAPH_REPORT.md")
    if os.path.exists(rep):
        with open(rep, encoding="utf-8") as f:
            docs["GRAPH_REPORT.md"] = f.read()
    return docs


def load_archify_diagrams(wiki_dir: str) -> list[dict[str, str]]:
    """Descubre diagramas HTML interactivos de Archify en wiki/archify-diagrams/."""
    diag_dir = os.path.join(wiki_dir, "archify-diagrams")
    items: list[dict[str, str]] = []
    if not os.path.isdir(diag_dir):
        return items
    for path in sorted(glob.glob(os.path.join(diag_dir, "*.html"))):
        base = os.path.basename(path)
        title = base[:-5].replace("_", " ").capitalize()
        subtitle = "Diagrama interactivo Archify"
        # Leer título desde el JSON hermano si existe
        for suffix in (".architecture.json", ".dataflow.json", ".workflow.json", ".sequence.json"):
            cand = os.path.join(diag_dir, base[:-5] + suffix)
            if os.path.exists(cand):
                try:
                    with open(cand, encoding="utf-8") as jf:
                        meta = json.load(jf).get("meta", {})
                        if meta.get("title"):
                            title = meta["title"]
                        subtitle = f"Archify ({suffix.split('.')[1]}) · SVG interactivo"
                except Exception:
                    pass
                break
        items.append({
            "file": base,
            "href": "../archify-diagrams/" + base,
            "title": title,
            "subtitle": subtitle,
        })
    return items


def build_injection(docs: dict[str, str], diagrams: list[dict[str, str]]) -> str:
    docs_json = json.dumps(docs, ensure_ascii=False).replace("</", "<\\/")
    diags_json = json.dumps(diagrams, ensure_ascii=False).replace("</", "<\\/")
    return f"""{MARKER_START}
<style>
  #sidebar {{ position: relative; min-width: 240px; max-width: 68vw; flex-shrink: 0; }}
  #sidebar-resizer {{
    position: absolute; top: 0; left: 0; bottom: 0; width: 7px;
    cursor: ew-resize; z-index: 50; background: transparent;
    transition: background 0.15s ease;
  }}
  #sidebar-resizer:hover, #sidebar-resizer.dragging {{
    background: rgba(59, 130, 246, 0.55);
  }}
  .sidebar-width-toggle {{
    cursor: pointer; border: 1px solid var(--border, #334155);
    background: transparent; color: var(--text-2, #94a3b8);
    border-radius: 5px; padding: 2px 7px; font-size: 11px; font-weight: 600;
    margin-left: auto; flex-shrink: 0;
  }}
  .sidebar-width-toggle:hover {{
    background: rgba(59, 130, 246, 0.18); color: #93c5fd; border-color: #3b82f6;
  }}
  .wiki-preview-btn {{
    display: flex; align-items: center; gap: 6px; box-sizing: border-box;
    margin: 8px 0 4px 0; padding: 6px 10px; width: 100%; max-width: 100%;
    justify-content: flex-start; cursor: pointer; font-weight: 600; font-size: 12px;
    border-radius: 6px; border: 1px solid #3b82f6; overflow: hidden;
    background: rgba(59, 130, 246, 0.16); color: #93c5fd;
    transition: background 0.15s ease;
  }}
  .wiki-preview-btn:hover {{ background: rgba(59, 130, 246, 0.30); }}
  .wiki-btn-icon {{ flex-shrink: 0; }}
  .wiki-btn-label {{
    overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
    min-width: 0; flex: 1; text-align: left;
  }}
  .wiki-snippet {{
    margin-top: 6px; padding: 7px 8px; border-radius: 6px; box-sizing: border-box;
    background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.10);
    font-size: 11px; line-height: 1.45; color: var(--text-2, #cbd5e1);
    max-height: 130px; overflow-y: auto; word-break: break-word;
  }}
  .wiki-snippet b {{ color: var(--text-1, #f8fafc); }}
  .neighbor-src {{
    display: block; font-size: 10px; opacity: 0.65; margin-top: 1px;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  }}
  #wiki-drawer {{
    position: fixed; top: 14px; right: 14px; bottom: 14px; width: min(680px, 52vw);
    min-width: 320px; max-width: 92vw;
    z-index: 9999; display: none; flex-direction: column;
    background: #0f172a; color: #e2e8f0;
    border: 1px solid #334155; border-radius: 10px;
    box-shadow: 0 20px 50px rgba(0,0,0,0.65); overflow: hidden;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  }}
  #wiki-drawer.open {{ display: flex; }}
  #wiki-drawer-resizer {{
    position: absolute; top: 0; left: 0; bottom: 0; width: 7px;
    cursor: ew-resize; z-index: 10; background: transparent;
    transition: background 0.15s ease;
  }}
  #wiki-drawer-resizer:hover, #wiki-drawer-resizer.dragging {{
    background: rgba(59, 130, 246, 0.55);
  }}
  #wiki-drawer-header {{
    display: flex; align-items: center; justify-content: space-between;
    padding: 12px 16px; background: #1e293b; border-bottom: 1px solid #334155;
    gap: 8px;
  }}
  #wiki-drawer-title {{
    font-size: 13px; font-weight: 700; color: #93c5fd;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    min-width: 0; flex: 1;
  }}
  .wiki-drawer-actions {{ display: flex; align-items: center; gap: 6px; flex-shrink: 0; }}
  #wiki-drawer-expand, #wiki-drawer-close {{
    cursor: pointer; border: 1px solid #475569; background: #0f172a; color: #e2e8f0;
    border-radius: 6px; padding: 4px 10px; font-size: 12px; font-weight: 600;
  }}
  #wiki-drawer-expand:hover, #wiki-drawer-close:hover {{ background: #334155; }}
  #wiki-drawer-body {{
    padding: 18px 22px; overflow-y: auto; flex: 1; font-size: 13.5px; line-height: 1.6;
  }}
  #wiki-drawer-body h1 {{ font-size: 19px; color: #f8fafc; border-bottom: 1px solid #334155; padding-bottom: 6px; margin: 4px 0 12px 0; }}
  #wiki-drawer-body h2 {{ font-size: 15.5px; color: #93c5fd; margin: 18px 0 8px 0; border-bottom: 1px solid #1e293b; padding-bottom: 3px; }}
  #wiki-drawer-body h3 {{ font-size: 14px; color: #cbd5e1; margin: 14px 0 6px 0; }}
  #wiki-drawer-body p {{ margin: 6px 0 10px 0; }}
  #wiki-drawer-body ul, #wiki-drawer-body ol {{ padding-left: 20px; margin: 6px 0 10px 0; }}
  #wiki-drawer-body li {{ margin: 3px 0; }}
  #wiki-drawer-body blockquote {{
    margin: 10px 0; padding: 8px 12px; border-left: 3px solid #3b82f6;
    background: rgba(59,130,246,0.08); color: #cbd5e1; border-radius: 0 6px 6px 0;
  }}
  #wiki-drawer-body code {{
    background: #1e293b; color: #fbbf24; padding: 1px 5px; border-radius: 4px;
    font-family: Consolas, monospace; font-size: 12px;
  }}
  #wiki-drawer-body pre {{
    background: #020617; border: 1px solid #1e293b; padding: 10px 12px;
    border-radius: 6px; overflow-x: auto; margin: 10px 0;
  }}
  #wiki-drawer-body pre code {{ background: transparent; color: #e2e8f0; padding: 0; }}
  #wiki-drawer-body table {{
    width: 100%; border-collapse: collapse; margin: 10px 0 14px 0; font-size: 12px;
  }}
  #wiki-drawer-body th, #wiki-drawer-body td {{
    border: 1px solid #334155; padding: 6px 8px; text-align: left; vertical-align: top;
  }}
  #wiki-drawer-body th {{ background: #1e293b; color: #93c5fd; font-weight: 600; }}
  #wiki-drawer-body tr:nth-child(even) {{ background: rgba(255,255,255,0.02); }}
  #wiki-drawer-body a.wiki-md-link {{
    color: #60a5fa; text-decoration: underline; cursor: pointer; font-weight: 500;
  }}
  #wiki-drawer-body hr {{ border: none; border-top: 1px solid #334155; margin: 14px 0; }}
  .wiki-math-block {{
    margin: 10px 0; padding: 10px 14px; border-radius: 6px;
    background: rgba(15, 23, 42, 0.72); border: 1px solid #1e293b;
    overflow-x: auto; text-align: center; font-family: "Cambria Math", "Times New Roman", serif;
    font-size: 14.5px; color: #e2e8f0;
  }}
  .wiki-math-inline {{
    font-family: "Cambria Math", "Times New Roman", serif;
    color: #bae6fd; padding: 0 2px;
  }}
  #graph-quick-bar {{
    position: fixed; left: 14px; bottom: 14px; z-index: 40;
    display: flex; flex-wrap: wrap; gap: 6px; padding: 6px 8px;
    background: rgba(15, 23, 42, 0.88); backdrop-filter: blur(8px);
    border: 1px solid #334155; border-radius: 9px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.45);
  }}
  #graph-quick-bar button {{
    cursor: pointer; border: 1px solid #475569; background: #1e293b; color: #e2e8f0;
    border-radius: 6px; padding: 4px 9px; font-size: 11.5px; font-weight: 600;
    transition: background 0.15s ease, border-color 0.15s ease;
  }}
  #graph-quick-bar button:hover {{ background: #334155; border-color: #60a5fa; }}
  #graph-quick-bar button.active {{ background: rgba(59, 130, 246, 0.25); border-color: #3b82f6; color: #93c5fd; }}

  /* Sidebar tabs: Grafo vs Documentos (.md) */
  #sb-tabs {{
    display: flex; gap: 4px; padding: 6px 10px;
    border-bottom: 1px solid var(--border, #334155);
    background: rgba(15, 23, 42, 0.25); flex-shrink: 0;
  }}
  .sb-tab-btn {{
    flex: 1; cursor: pointer; border: 1px solid var(--border, #334155);
    background: transparent; color: var(--text-2, #94a3b8);
    border-radius: 6px; padding: 5px 8px; font-size: 11.5px; font-weight: 600;
    transition: all 0.15s ease;
  }}
  .sb-tab-btn:hover {{ border-color: #60a5fa; color: #e2e8f0; }}
  .sb-tab-btn.active {{
    background: rgba(59, 130, 246, 0.22); border-color: #3b82f6; color: #93c5fd;
  }}
  #sb-docs-pane {{
    display: none; flex-direction: column; flex: 1; min-height: 0; overflow: hidden;
  }}
  #sb-docs-pane.active {{ display: flex; }}
  #sb-docs-search-wrap {{
    padding: 8px 10px; border-bottom: 1px solid var(--border, #334155); flex-shrink: 0;
  }}
  #sb-docs-search {{
    width: 100%; box-sizing: border-box; padding: 6px 9px; border-radius: 6px;
    border: 1px solid var(--border, #334155); background: rgba(15, 23, 42, 0.55);
    color: inherit; font-size: 12px; outline: none;
  }}
  #sb-docs-search:focus {{ border-color: #3b82f6; }}
  #sb-docs-list {{
    flex: 1; overflow-y: auto; padding: 6px 8px 14px 8px;
  }}
  .sb-doc-group-title {{
    font-size: 10.5px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em;
    color: #93c5fd; padding: 8px 4px 4px 4px; margin-top: 4px;
    border-bottom: 1px solid rgba(51, 65, 85, 0.6);
  }}
  .sb-doc-item {{
    display: flex; align-items: center; gap: 6px; padding: 6px 7px; margin: 3px 0;
    border-radius: 6px; border: 1px solid transparent; cursor: pointer;
    transition: background 0.12s ease, border-color 0.12s ease;
  }}
  .sb-doc-item:hover {{
    background: rgba(59, 130, 246, 0.14); border-color: rgba(59, 130, 246, 0.45);
  }}
  .sb-doc-item.current {{
    background: rgba(59, 130, 246, 0.22); border-color: #3b82f6;
  }}
  .sb-doc-main {{ flex: 1; min-width: 0; }}
  .sb-doc-name {{
    font-size: 11.5px; font-weight: 600; color: inherit;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  }}
  .sb-doc-sub {{
    font-size: 10px; opacity: 0.72; margin-top: 1px;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  }}
  .sb-doc-node-btn {{
    flex-shrink: 0; cursor: pointer; border: 1px solid var(--border, #475569);
    background: transparent; color: #94a3b8; border-radius: 5px;
    padding: 2px 6px; font-size: 10px; font-weight: 600;
  }}
  .sb-doc-node-btn:hover {{
    background: rgba(59, 130, 246, 0.25); color: #93c5fd; border-color: #3b82f6;
  }}
  #sb-diags-pane {{
    display: none; flex-direction: column; flex: 1; min-height: 0; overflow-y: auto;
    padding: 8px 10px 14px 10px;
  }}
  #sb-diags-pane.active {{ display: flex; }}
  .sb-diag-card {{
    padding: 10px 11px; margin: 5px 0; border-radius: 8px;
    border: 1px solid var(--border, #334155); background: rgba(15, 23, 42, 0.45);
    cursor: pointer; transition: border-color 0.15s ease, background 0.15s ease;
  }}
  .sb-diag-card:hover {{
    border-color: #3b82f6; background: rgba(59, 130, 246, 0.14);
  }}
  .sb-diag-title {{ font-size: 12px; font-weight: 700; color: #93c5fd; margin-bottom: 3px; }}
  .sb-diag-sub {{ font-size: 10.5px; opacity: 0.78; margin-bottom: 7px; }}
  .sb-diag-actions {{ display: flex; gap: 6px; }}
  .sb-diag-actions button, .sb-diag-actions a {{
    font-size: 10.5px; font-weight: 600; padding: 3px 8px; border-radius: 5px;
    border: 1px solid #475569; background: #1e293b; color: #e2e8f0;
    text-decoration: none; cursor: pointer;
  }}
  .sb-diag-actions button:hover, .sb-diag-actions a:hover {{
    border-color: #60a5fa; background: #334155; color: #93c5fd;
  }}
  #archify-modal {{
    position: fixed; inset: 16px; z-index: 10000; display: none; flex-direction: column;
    background: #0f172a; border: 1px solid #334155; border-radius: 10px;
    box-shadow: 0 24px 60px rgba(0,0,0,0.75); overflow: hidden;
  }}
  #archify-modal.open {{ display: flex; }}
  #archify-modal-header {{
    display: flex; align-items: center; justify-content: space-between; gap: 10px;
    padding: 10px 14px; background: #1e293b; border-bottom: 1px solid #334155;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  }}
  #archify-modal-title {{ font-size: 13px; font-weight: 700; color: #93c5fd; }}
  #archify-modal-actions {{ display: flex; gap: 8px; align-items: center; }}
  #archify-modal-actions a, #archify-modal-actions button {{
    cursor: pointer; border: 1px solid #475569; background: #0f172a; color: #e2e8f0;
    border-radius: 6px; padding: 4px 10px; font-size: 12px; font-weight: 600; text-decoration: none;
  }}
  #archify-modal-actions a:hover, #archify-modal-actions button:hover {{ background: #334155; }}
  #archify-iframe {{ flex: 1; width: 100%; border: none; background: #0b1120; }}
</style>

<div id="graph-quick-bar">
  <button id="gqb-docs" type="button" title="Abrir biblioteca de archivos .md">📚 Documentos</button>
  <button id="gqb-diags" type="button" title="Abrir diagramas interactivos Archify y Planos PDF">🗺 Archify / Planos</button>
  <a id="gqb-star3d" href="starmap3d.html" title="Abrir vista opcional Constelación 3D (Star Map)" style="display:inline-flex;align-items:center;text-decoration:none;border:1px solid #475569;background:#1e293b;color:#7dd3fc;border-radius:6px;padding:4px 9px;font-size:11.5px;font-weight:600;">✨ 3D</a>
  <button id="gqb-fit" type="button" title="Centrar todo el grafo">⌖ Centrar</button>
  <button id="gqb-labels" type="button" title="Mostrar u ocultar todas las etiquetas">🏷 Etiquetas</button>
  <button id="gqb-layout" type="button" title="Alternar vista orgánica / jerárquica">🌿 Orgánico</button>
  <button id="gqb-clear" type="button" title="Limpiar selección y modo foco">✕ Limpiar foco</button>
</div>

<div id="archify-modal">
  <div id="archify-modal-header">
    <div id="archify-modal-title">🗺 Diagrama Archify</div>
    <div id="archify-modal-actions">
      <a id="archify-modal-ext" href="#" target="_blank" rel="noopener">↗ Abrir en pestaña</a>
      <button id="archify-modal-close" type="button">Cerrar (Esc)</button>
    </div>
  </div>
  <iframe id="archify-iframe" src="about:blank"></iframe>
</div>

<div id="wiki-drawer">
  <div id="wiki-drawer-resizer" title="Arrastra para redimensionar"></div>
  <div id="wiki-drawer-header">
    <div id="wiki-drawer-title">Documento</div>
    <div class="wiki-drawer-actions">
      <button id="wiki-drawer-expand" type="button" title="Expandir o acortar visor">⤢ Expandir</button>
      <button id="wiki-drawer-close" type="button">Cerrar (Esc)</button>
    </div>
  </div>
  <div id="wiki-drawer-body"></div>
</div>

<script>
(function() {{
  window.WIKI_DOCS = {docs_json};
  window.ARCHIFY_DIAGRAMS = {diags_json};

  function stripFrontmatter(md) {{
    return md.replace(/^---[\\r\\n]+[\\s\\S]*?[\\r\\n]+---[\\r\\n]*/, '');
  }}

  function escHtml(s) {{
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }}

  function offlineTexToHtml(tex) {{
    let t = escHtml(tex.trim());
    t = t.replace(/\\\\xrightarrow\\{{([^}}]*)\\}}/g, ' &rarr;<sup>$1</sup> ');
    t = t.replace(/\\\\longrightarrow|\\\\rightarrow|\\\\to(?![A-Za-z])/g, ' &rarr; ');
    t = t.replace(/\\\\implies/g, ' &rArr; ');
    t = t.replace(/\\\\cdot/g, '&middot;');
    t = t.replace(/\\\\times/g, '&times;');
    t = t.replace(/\\\\approx/g, '&approx;');
    t = t.replace(/\\\\le(?![A-Za-z])/g, '&le;').replace(/\\\\ge(?![A-Za-z])/g, '&ge;');
    t = t.replace(/\\\\in(?![A-Za-z])/g, '&isin;').replace(/\\\\infty/g, '&infin;');
    t = t.replace(/\\\\sum/g, '&Sigma;').replace(/\\\\int/g, '&int;');
    t = t.replace(/\\\\mu(?![A-Za-z])/g, '&mu;').replace(/\\\\eta(?![A-Za-z])/g, '&eta;')
         .replace(/\\\\tau(?![A-Za-z])/g, '&tau;').replace(/\\\\rho(?![A-Za-z])/g, '&rho;')
         .replace(/\\\\Delta/g, '&Delta;').replace(/\\\\Sigma/g, '&Sigma;')
         .replace(/\\\\alpha/g, '&alpha;').replace(/\\\\lambda/g, '&lambda;')
         .replace(/\\\\pi(?![A-Za-z])/g, '&pi;').replace(/\\\\psi(?![A-Za-z])/g, '&psi;')
         .replace(/\\\\beta/g, '&beta;').replace(/\\\\varnothing|\\\\emptyset/g, '&empty;')
         .replace(/\\\\circ/g, '&deg;');
    t = t.replace(/\\\\(text|mathrm|textit|textbf|mathbf)\\{{([^}}]*)\\}}/g, '$2');
    t = t.replace(/\\\\dot\\{{([^}}]*)\\}}/g, '$1&#775;');
    t = t.replace(/\\\\bar\\{{([^}}]*)\\}}/g, '$1&#772;');
    t = t.replace(/\\\\(exp|ln|log|max|min)(?![A-Za-z])/g, '$1');
    for (let k = 0; k < 3; k++) {{
      t = t.replace(/\\\\d?frac\\{{([^{{}}]*)\\}}\\{{([^{{}}]*)\\}}/g, '($1)/($2)');
      t = t.replace(/\\\\sqrt\\{{([^{{}}]*)\\}}/g, '&radic;($1)');
    }}
    t = t.replace(/\\\\(left|right)(?![A-Za-z])/g, '');
    t = t.replace(/\\\\(qquad|quad)/g, ' &nbsp;&nbsp; ');
    t = t.replace(/\\\\[,;!]/g, '');
    t = t.replace(/\\\\%/g, '%').replace(/\\\\&amp;/g, '&amp;');
    t = t.replace(/_\\{{([^}}]*)\\}}/g, '<sub>$1</sub>').replace(/_([A-Za-z0-9])/g, '<sub>$1</sub>');
    t = t.replace(/\\^\\{{([^}}]*)\\}}/g, '<sup>$1</sup>').replace(/\\^([A-Za-z0-9]|&deg;)/g, '<sup>$1</sup>');
    t = t.replace(/<sup>&deg;<\\/sup>/g, '&deg;');
    return t;
  }}

  function renderMathExpr(tex, displayMode) {{
    const safeTex = String(tex).replace(/\\\\,\\s*\\^(\\\\circ|\\{{\\\\circ\\}})/g, '\\\\,{{}}^{{\\\\circ}}');
    if (window.katex && typeof window.katex.renderToString === 'function') {{
      try {{
        return window.katex.renderToString(safeTex, {{ displayMode: !!displayMode, throwOnError: false }});
      }} catch (e) {{}}
    }}
    const html = offlineTexToHtml(safeTex);
    return displayMode
      ? '<div class="wiki-math-block">' + html + '</div>'
      : '<span class="wiki-math-inline">' + html + '</span>';
  }}

  let _currentWikiDoc = null;
  // Load KaTeX asynchronously if online; re-render open doc when loaded; offline fallback works automatically
  (function loadKatexIfOnline() {{
    if (window.katex) return;
    const link = document.createElement('link');
    link.rel = 'stylesheet';
    link.href = 'https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css';
    document.head.appendChild(link);
    const sc = document.createElement('script');
    sc.src = 'https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js';
    sc.async = true;
    sc.onload = function() {{
      if (_currentWikiDoc && document.getElementById('wiki-drawer').classList.contains('open')) {{
        openWikiDoc(_currentWikiDoc);
      }}
    }};
    document.head.appendChild(sc);
  }})();

  function inlineMd(s) {{
    const mathTokens = [];
    let raw = String(s);
    raw = raw.replace(/\\$\\$([^$]+)\\$\\$/g, function(_, tex) {{
      mathTokens.push({{ tex: tex, disp: true }});
      return '@@MATH_' + (mathTokens.length - 1) + '@@';
    }});
    raw = raw.replace(/\\$([^$]+)\\$/g, function(_, tex) {{
      mathTokens.push({{ tex: tex, disp: false }});
      return '@@MATH_' + (mathTokens.length - 1) + '@@';
    }});
    let out = escHtml(raw);
    // Inline code
    out = out.replace(/`([^`]+)`/g, '<code>$1</code>');
    // Bold
    out = out.replace(/\\*\\*([^*]+)\\*\\*/g, '<b>$1</b>');
    // Italic
    out = out.replace(/(^|[^*])\\*([^*]+)\\*/g, '$1<i>$2</i>');
    // Markdown links to local .md files (root wiki or articulos/ subfolder)
    out = out.replace(/\\[([^\\]]+)\\]\\(([^)]+)\\)/g, function(_, text, href) {{
      const noHash = href.split('#')[0].replace(/^\\.\\//, '').replace(/^\\.\\.\\//, '');
      const base = noHash.split('/').pop();
      const target = window.WIKI_DOCS[noHash] ? noHash : (window.WIKI_DOCS['articulos/' + base] && noHash.includes('articulos/') ? 'articulos/' + base : (window.WIKI_DOCS[base] ? base : null));
      if (target) {{
        return '<a class="wiki-md-link" data-doc="' + escHtml(target) + '">' + text + '</a>';
      }}
      return '<span style="color:#93c5fd">' + text + '</span>';
    }});
    out = out.replace(/@@MATH_(\\d+)@@/g, function(_, idx) {{
      const tok = mathTokens[Number(idx)];
      return tok ? renderMathExpr(tok.tex, tok.disp) : '';
    }});
    return out;
  }}

  function renderMarkdown(md) {{
    const lines = stripFrontmatter(md).split(/\\r?\\n/);
    let html = [];
    let inCode = false, codeBuf = [];
    let inList = false;
    let i = 0;

    function closeList() {{ if (inList) {{ html.push('</ul>'); inList = false; }} }}

    while (i < lines.length) {{
      const line = lines[i];
      if (line.trim().startsWith('```')) {{
        closeList();
        if (!inCode) {{ inCode = true; codeBuf = []; }}
        else {{
          inCode = false;
          html.push('<pre><code>' + escHtml(codeBuf.join('\\n')) + '</code></pre>');
        }}
        i++; continue;
      }}
      if (inCode) {{ codeBuf.push(line); i++; continue; }}

      // Multiline display math $$ ... $$
      if (line.trim() === '$$') {{
        closeList();
        i++;
        let mathBuf = [];
        while (i < lines.length && lines[i].trim() !== '$$') {{
          mathBuf.push(lines[i]);
          i++;
        }}
        i++;
        html.push(renderMathExpr(mathBuf.join('\\n'), true));
        continue;
      }}

      // Tables
      if (line.trim().startsWith('|') && i + 1 < lines.length && lines[i + 1].trim().match(/^\\|[\\s:\\-|]+\\|?$/)) {{
        closeList();
        const parseRow = r => r.trim().replace(/^\\|/, '').replace(/\\|$/, '').split('|').map(c => c.trim());
        const headers = parseRow(line);
        let th = '<tr>' + headers.map(h => '<th>' + inlineMd(h) + '</th>').join('') + '</tr>';
        i += 2;
        let rows = [];
        while (i < lines.length && lines[i].trim().startsWith('|')) {{
          const cols = parseRow(lines[i]);
          rows.push('<tr>' + cols.map(c => '<td>' + inlineMd(c) + '</td>').join('') + '</tr>');
          i++;
        }}
        html.push('<table><thead>' + th + '</thead><tbody>' + rows.join('') + '</tbody></table>');
        continue;
      }}

      const trimmed = line.trim();
      if (!trimmed) {{ closeList(); i++; continue; }}
      if (trimmed === '---' || trimmed === '***') {{ closeList(); html.push('<hr/>'); i++; continue; }}
      if (trimmed.startsWith('### ')) {{ closeList(); html.push('<h3>' + inlineMd(trimmed.slice(4)) + '</h3>'); i++; continue; }}
      if (trimmed.startsWith('## ')) {{ closeList(); html.push('<h2>' + inlineMd(trimmed.slice(3)) + '</h2>'); i++; continue; }}
      if (trimmed.startsWith('# ')) {{ closeList(); html.push('<h1>' + inlineMd(trimmed.slice(2)) + '</h1>'); i++; continue; }}
      if (trimmed.startsWith('> ')) {{ closeList(); html.push('<blockquote>' + inlineMd(trimmed.slice(2)) + '</blockquote>'); i++; continue; }}
      if (trimmed.match(/^[-*]\\s+/) || trimmed.match(/^\\d+\\.\\s+/)) {{
        if (!inList) {{ html.push('<ul>'); inList = true; }}
        html.push('<li>' + inlineMd(trimmed.replace(/^([-*]|\\d+\\.)\\s+/, '')) + '</li>');
        i++; continue;
      }}
      closeList();
      html.push('<p>' + inlineMd(trimmed) + '</p>');
      i++;
    }}
    closeList();
    return html.join('\\n');
  }}

  function openWikiDoc(docName) {{
    const content = window.WIKI_DOCS[docName];
    if (!content) return;
    _currentWikiDoc = docName;
    document.getElementById('wiki-drawer-title').textContent = '📄 ' + docName;
    document.getElementById('wiki-drawer-body').innerHTML = renderMarkdown(content);
    document.getElementById('wiki-drawer-body').scrollTop = 0;
    document.getElementById('wiki-drawer').classList.add('open');
  }}

  function getDocSummary(docName) {{
    const content = window.WIKI_DOCS[docName];
    if (!content) return '';
    const body = stripFrontmatter(content);
    const headings = body.split(/\\r?\\n/).filter(l => l.startsWith('## ')).map(l => l.replace(/^##\\s+/, '').trim()).slice(0, 5);
    if (!headings.length) return '';
    return '<div class="wiki-snippet"><b>Secciones en ' + escHtml(docName) + ':</b><br>• ' + headings.map(escHtml).join('<br>• ') + '</div>';
  }}

  document.getElementById('wiki-drawer-close').addEventListener('click', () => {{
    document.getElementById('wiki-drawer').classList.remove('open');
  }});
  const drawerEl = document.getElementById('wiki-drawer');
  const drawerExpandBtn = document.getElementById('wiki-drawer-expand');
  let drawerExpanded = false;
  drawerExpandBtn.addEventListener('click', () => {{
    drawerExpanded = !drawerExpanded;
    drawerEl.style.width = drawerExpanded ? '88vw' : 'min(680px, 52vw)';
    drawerExpandBtn.textContent = drawerExpanded ? '⤡ Acortar' : '⤢ Expandir';
  }});

  // Drag-to-resize helper for right-anchored panels (#sidebar and #wiki-drawer)
  function attachLeftResizer(panelEl, handleEl, minW, maxRatio, storageKey) {{
    if (!panelEl || !handleEl) return;
    if (storageKey) {{
      const saved = parseInt(localStorage.getItem(storageKey) || '', 10);
      if (saved && saved >= minW) panelEl.style.width = saved + 'px';
    }}
    let dragging = false;
    handleEl.addEventListener('mousedown', e => {{
      dragging = true;
      handleEl.classList.add('dragging');
      document.body.style.cursor = 'ew-resize';
      document.body.style.userSelect = 'none';
      e.preventDefault();
    }});
    window.addEventListener('mousemove', e => {{
      if (!dragging) return;
      const maxW = Math.floor(window.innerWidth * maxRatio);
      const newW = Math.max(minW, Math.min(maxW, window.innerWidth - e.clientX));
      panelEl.style.width = newW + 'px';
      if (storageKey) localStorage.setItem(storageKey, String(newW));
    }});
    window.addEventListener('mouseup', () => {{
      if (!dragging) return;
      dragging = false;
      handleEl.classList.remove('dragging');
      document.body.style.cursor = '';
      document.body.style.userSelect = '';
      if (typeof network !== 'undefined' && network && typeof network.redraw === 'function') {{
        network.redraw();
      }}
    }});
  }}

  // Make Graphify's right #sidebar resizable + add quick expand/collapse button
  const sidebarEl = document.getElementById('sidebar');
  if (sidebarEl) {{
    const sbHandle = document.createElement('div');
    sbHandle.id = 'sidebar-resizer';
    sbHandle.title = 'Arrastra para ensanchar o acortar el panel';
    sidebarEl.appendChild(sbHandle);
    attachLeftResizer(sidebarEl, sbHandle, 240, 0.65, 'tfg_wiki_sidebar_w');

    const themeWrap = document.getElementById('theme-wrap');
    if (themeWrap) {{
      const toggleBtn = document.createElement('button');
      toggleBtn.type = 'button';
      toggleBtn.className = 'sidebar-width-toggle';
      toggleBtn.title = 'Expandir o acortar el panel lateral';
      toggleBtn.textContent = '⤢ Ancho';
      toggleBtn.addEventListener('click', () => {{
        const cur = sidebarEl.getBoundingClientRect().width;
        const target = cur < 390 ? 460 : 280;
        sidebarEl.style.width = target + 'px';
        localStorage.setItem('tfg_wiki_sidebar_w', String(target));
        toggleBtn.textContent = target > 390 ? '⤡ Normal' : '⤢ Ancho';
        if (typeof network !== 'undefined' && network && typeof network.redraw === 'function') network.redraw();
      }});
      themeWrap.appendChild(toggleBtn);
    }}

    // Inject 2-tab switcher (Grafo | Documentos .md) right below #theme-wrap
    const graphPaneIds = ['search-wrap', 'info-panel', 'legend-wrap', 'stats'];
    const graphPaneEls = graphPaneIds.map(id => document.getElementById(id)).filter(Boolean);

    const tabsBar = document.createElement('div');
    tabsBar.id = 'sb-tabs';
    tabsBar.innerHTML =
      '<button type="button" class="sb-tab-btn active" data-tab="graph">🕸 Grafo</button>' +
      '<button type="button" class="sb-tab-btn" data-tab="docs">📚 Docs (' + Object.keys(window.WIKI_DOCS).length + ')</button>' +
      '<button type="button" class="sb-tab-btn" data-tab="diags">🗺 Archify (' + window.ARCHIFY_DIAGRAMS.length + ')</button>';

    const docsPane = document.createElement('div');
    docsPane.id = 'sb-docs-pane';
    docsPane.innerHTML =
      '<div id="sb-docs-search-wrap">' +
        '<input id="sb-docs-search" type="text" placeholder="Filtrar .md por nombre, título o texto..." autocomplete="off">' +
      '</div>' +
      '<div id="sb-docs-list"></div>';

    const diagsPane = document.createElement('div');
    diagsPane.id = 'sb-diags-pane';

    if (themeWrap && themeWrap.nextSibling) {{
      sidebarEl.insertBefore(tabsBar, themeWrap.nextSibling);
      sidebarEl.insertBefore(docsPane, tabsBar.nextSibling);
      sidebarEl.insertBefore(diagsPane, docsPane.nextSibling);
    }} else {{
      sidebarEl.prepend(diagsPane);
      sidebarEl.prepend(docsPane);
      sidebarEl.prepend(tabsBar);
    }}

    const archifyModal = document.getElementById('archify-modal');
    const archifyIframe = document.getElementById('archify-iframe');
    const archifyTitle = document.getElementById('archify-modal-title');
    const archifyExt = document.getElementById('archify-modal-ext');
    function openArchifyDiagram(item) {{
      if (!item || !archifyModal) return;
      archifyTitle.textContent = '🗺 ' + item.title;
      archifyExt.href = item.href;
      archifyIframe.src = item.href;
      archifyModal.classList.add('open');
    }}
    const archifyCloseBtn = document.getElementById('archify-modal-close');
    if (archifyCloseBtn) {{
      archifyCloseBtn.addEventListener('click', () => {{
        archifyModal.classList.remove('open');
        archifyIframe.src = 'about:blank';
      }});
    }}

    const PLANOS_PDF = [
      {{ title: '1 · Situación', subtitle: 'Andalucía / Granada / Loja (A3)', href: '../../Localizacion/figuras/Situacion_A3.pdf' }},
      {{ title: '2 · Emplazamiento', subtitle: 'P.I. San Isidro, Loja (A3)', href: '../../Localizacion/figuras/Localizacion_A3.pdf' }},
      {{ title: '3 · Distribución en planta', subtitle: 'Parcela 24.637 m² y zonas', href: '../../Implantacion/figuras/plano_implantacion_parcela.pdf' }},
      {{ title: '4 · Implantación general', subtitle: 'Lámina general de implantación', href: '../../Implantacion/Plano%20de%20implantaci%C3%B3n%20general.pdf' }},
      {{ title: '5 · Equipo detallado (Biorreactor)', subtitle: 'Pendiente de exportar a PDF', href: '' }},
      {{ title: '6 · Diagrama de flujo', subtitle: 'PFD de equipos y corrientes', href: '../../../Servicios_Basicos_Agua/Doc/Fotos/D-flujo.pdf' }},
      {{ title: '7 · P&ID', subtitle: 'Pendiente de exportar a PDF', href: '' }},
      {{ title: '8 · Tuberías y bombas', subtitle: 'Pendiente de exportar a PDF', href: '' }},
      {{ title: '9 · Red de abastecimiento', subtitle: 'Pendiente de exportar a PDF', href: '' }},
      {{ title: 'Tomo I · Memoria Técnica (PDF)', subtitle: 'Documento entregable completo', href: '../../TOMO1/tomo1_memoria.pdf' }}
    ];

    function renderDiagsList() {{
      let html = '<div class="sb-doc-group-title">🗺 Diagramas Interactivos Archify (' + window.ARCHIFY_DIAGRAMS.length + ')</div>';
      html += window.ARCHIFY_DIAGRAMS.map((d, idx) =>
        '<div class="sb-diag-card" data-kind="archify" data-idx="' + idx + '">' +
          '<div class="sb-diag-title">' + escHtml(d.title) + '</div>' +
          '<div class="sb-diag-sub">' + escHtml(d.subtitle) + '</div>' +
          '<div class="sb-diag-actions">' +
            '<button type="button">▶ Abrir aquí</button>' +
            '<a href="' + escHtml(d.href) + '" target="_blank" rel="noopener" onclick="event.stopPropagation()">↗ Nueva pestaña</a>' +
          '</div>' +
        '</div>'
      ).join('');
      html += '<div class="sb-doc-group-title">✨ Vista Alternativa 3D</div>' +
        '<div class="sb-diag-card" data-kind="star3d">' +
          '<div class="sb-diag-title">✨ Constelación 3D (Star Map)</div>' +
          '<div class="sb-diag-sub">Grafo 3D interactivo con partículas y estrellas</div>' +
          '<div class="sb-diag-actions"><a href="starmap3d.html" onclick="event.stopPropagation()">▶ Abrir Star Map 3D</a></div>' +
        '</div>';
      html += '<div class="sb-doc-group-title">📐 Tomo II — Planos (1–9) y Memoria</div>';
      html += PLANOS_PDF.map((p, idx) =>
        p.href
          ? '<div class="sb-diag-card" data-kind="pdf" data-idx="' + idx + '">' +
              '<div class="sb-diag-title">' + escHtml(p.title) + '</div>' +
              '<div class="sb-diag-sub">' + escHtml(p.subtitle) + '</div>' +
              '<div class="sb-diag-actions">' +
                '<button type="button">👁 Ver PDF aquí</button>' +
                '<a href="' + escHtml(p.href) + '" target="_blank" rel="noopener" onclick="event.stopPropagation()">↗ Abrir PDF</a>' +
              '</div>' +
            '</div>'
          : '<div class="sb-diag-card" style="opacity:0.55;cursor:not-allowed;border-style:dashed;">' +
              '<div class="sb-diag-title" style="color:#94a3b8;">' + escHtml(p.title) + '</div>' +
              '<div class="sb-diag-sub">' + escHtml(p.subtitle) + '</div>' +
            '</div>'
      ).join('');
      diagsPane.innerHTML = html;
    }}
    diagsPane.addEventListener('click', e => {{
      const card = e.target.closest('.sb-diag-card');
      if (!card) return;
      if (card.dataset.kind === 'star3d') {{ window.location.href = 'starmap3d.html'; return; }}
      if (card.dataset.kind === 'pdf') {{
        const p = PLANOS_PDF[Number(card.dataset.idx)];
        if (p) openArchifyDiagram(p);
        return;
      }}
      const item = window.ARCHIFY_DIAGRAMS[Number(card.dataset.idx)];
      openArchifyDiagram(item);
    }});

    // Map source_file -> first matching nodeId in graph
    const docToNodeId = {{}};
    if (typeof nodesDS !== 'undefined') {{
      nodesDS.forEach(n => {{
        if (n.source_file && !docToNodeId[n.source_file]) {{
          docToNodeId[n.source_file] = n.id;
        }}
      }});
    }}

    function extractDocTitle(docName, md) {{
      const body = stripFrontmatter(md);
      const m = body.match(/^#\\s+(.+)$/m);
      return m ? m[1].replace(/[*`]/g, '').trim() : docName;
    }}

    const docCatalog = Object.keys(window.WIKI_DOCS).sort().map(name => {{
      const md = window.WIKI_DOCS[name];
      const title = extractDocTitle(name, md);
      let group = 'system';
      if (name.startsWith('articulos/')) group = 'articles';
      else if (/^\\d\\d_/.test(name)) group = 'wiki';
      return {{
        name: name,
        title: title,
        group: group,
        searchBlob: (name + ' ' + title + ' ' + md.slice(0, 2500)).toLowerCase(),
        nodeId: docToNodeId[name] || null,
      }};
    }});

    function renderDocsList(filterText) {{
      const q = (filterText || '').trim().toLowerCase();
      const listEl = document.getElementById('sb-docs-list');
      if (!listEl) return;
      const groups = [
        {{ key: 'wiki', label: '📘 Wiki Técnica (00–19)' }},
        {{ key: 'articles', label: '🔬 Artículos Científicos (ES)' }},
        {{ key: 'system', label: '⚙ Sistema e Índices' }},
      ];
      let html = '';
      groups.forEach(g => {{
        const items = docCatalog.filter(d => d.group === g.key && (!q || d.searchBlob.includes(q)));
        if (!items.length) return;
        html += '<div class="sb-doc-group-title">' + g.label + ' (' + items.length + ')</div>';
        items.forEach(d => {{
          const activeCls = (_currentWikiDoc === d.name) ? ' current' : '';
          const shortName = d.name.replace(/^articulos\\//, '');
          const nodeBtn = d.nodeId
            ? '<button type="button" class="sb-doc-node-btn" data-nid="' + escHtml(d.nodeId) + '" title="Localizar nodo en el grafo">⌖ Nodo</button>'
            : '';
          html +=
            '<div class="sb-doc-item' + activeCls + '" data-doc="' + escHtml(d.name) + '">' +
              '<div class="sb-doc-main">' +
                '<div class="sb-doc-name">📄 ' + escHtml(shortName) + '</div>' +
                '<div class="sb-doc-sub">' + escHtml(d.title) + '</div>' +
              '</div>' +
              nodeBtn +
            '</div>';
        }});
      }});
      if (!html) {{
        html = '<div style="padding:14px;opacity:0.65;font-size:12px;">Sin documentos coincidentes.</div>';
      }}
      listEl.innerHTML = html;
    }}

    function switchSidebarTab(tabName) {{
      tabsBar.querySelectorAll('.sb-tab-btn').forEach(b => {{
        b.classList.toggle('active', b.dataset.tab === tabName);
      }});
      const isDocs = tabName === 'docs';
      const isDiags = tabName === 'diags';
      docsPane.classList.toggle('active', isDocs);
      diagsPane.classList.toggle('active', isDiags);
      graphPaneEls.forEach(el => {{ el.style.display = (isDocs || isDiags) ? 'none' : ''; }});
      const gqbDocs = document.getElementById('gqb-docs');
      if (gqbDocs) gqbDocs.classList.toggle('active', isDocs);
      const gqbDiags = document.getElementById('gqb-diags');
      if (gqbDiags) gqbDiags.classList.toggle('active', isDiags);
      if (isDocs) {{
        renderDocsList(document.getElementById('sb-docs-search').value);
      }} else if (isDiags) {{
        renderDiagsList();
      }}
    }}

    tabsBar.addEventListener('click', e => {{
      const btn = e.target.closest('.sb-tab-btn');
      if (btn && btn.dataset.tab) switchSidebarTab(btn.dataset.tab);
    }});

    const gqbDocsBtn = document.getElementById('gqb-docs');
    if (gqbDocsBtn) {{
      gqbDocsBtn.addEventListener('click', () => {{
        const isDocs = docsPane.classList.contains('active');
        switchSidebarTab(isDocs ? 'graph' : 'docs');
      }});
    }}
    const gqbDiagsBtn = document.getElementById('gqb-diags');
    if (gqbDiagsBtn) {{
      gqbDiagsBtn.addEventListener('click', () => {{
        const isDiags = diagsPane.classList.contains('active');
        switchSidebarTab(isDiags ? 'graph' : 'diags');
      }});
    }}

    document.getElementById('sb-docs-search').addEventListener('input', e => {{
      renderDocsList(e.target.value);
    }});

    document.getElementById('sb-docs-list').addEventListener('click', e => {{
      const nbtn = e.target.closest('.sb-doc-node-btn');
      if (nbtn && nbtn.dataset.nid) {{
        e.stopPropagation();
        const nid = nbtn.dataset.nid;
        switchSidebarTab('graph');
        if (typeof network !== 'undefined') {{
          network.selectNodes([nid]);
          network.focus(nid, {{ scale: 1.15, animation: {{ duration: 400 }} }});
          if (typeof window.showInfo === 'function') window.showInfo(nid);
        }}
        return;
      }}
      const item = e.target.closest('.sb-doc-item');
      if (item && item.dataset.doc) {{
        openWikiDoc(item.dataset.doc);
        renderDocsList(document.getElementById('sb-docs-search').value);
      }}
    }});
  }}
  attachLeftResizer(drawerEl, document.getElementById('wiki-drawer-resizer'), 320, 0.92, null);

  document.addEventListener('keydown', e => {{
    if (e.key === 'Escape') {{
      drawerEl.classList.remove('open');
      const am = document.getElementById('archify-modal');
      if (am && am.classList.contains('open')) {{
        am.classList.remove('open');
        const af = document.getElementById('archify-iframe');
        if (af) af.src = 'about:blank';
      }}
    }}
  }});
  document.addEventListener('click', e => {{
    const btn = e.target.closest('.wiki-preview-btn');
    if (btn && btn.dataset.doc) {{ openWikiDoc(btn.dataset.doc); return; }}
    const lnk = e.target.closest('.wiki-md-link');
    if (lnk && lnk.dataset.doc) {{ openWikiDoc(lnk.dataset.doc); return; }}
  }});

  // Wrap Graphify's showInfo() to inject preview button, sections snippet & neighbor file labels
  const _origShowInfo = window.showInfo;
  if (typeof _origShowInfo === 'function') {{
    window.showInfo = function(nodeId) {{
      _origShowInfo(nodeId);
      const n = (typeof nodesDS !== 'undefined') ? nodesDS.get(nodeId) : null;
      const box = document.getElementById('info-content');
      if (!n || !box) return;
      const src = n.source_file || '';
      if (src && window.WIKI_DOCS[src]) {{
        const insertHtml =
          '<button type="button" class="wiki-preview-btn" data-doc="' + escHtml(src) + '" title="Previsualizar ' + escHtml(src) + '">' +
            '<span class="wiki-btn-icon">📄</span>' +
            '<span class="wiki-btn-label">Previsualizar ' + escHtml(src) + '</span>' +
          '</button>' +
          getDocSummary(src);
        const nbList = box.querySelector('#neighbors-list');
        if (nbList) {{
          const header = nbList.previousElementSibling;
          const wrap = document.createElement('div');
          wrap.innerHTML = insertHtml;
          box.insertBefore(wrap, header || nbList);
        }} else {{
          box.insertAdjacentHTML('beforeend', insertHtml);
        }}
      }}
      // Show source file under each neighbor item
      box.querySelectorAll('.neighbor-link').forEach(el => {{
        const nb = nodesDS.get(el.dataset.nid);
        if (nb && nb.source_file && !el.querySelector('.neighbor-src')) {{
          const s = document.createElement('span');
          s.className = 'neighbor-src';
          s.textContent = '📄 ' + nb.source_file;
          el.appendChild(s);
        }}
      }});
    }};
  }}

  // Focus mode (dim non-neighbors on select) + quick toolbar controls
  if (typeof network !== 'undefined' && typeof nodesDS !== 'undefined' && typeof edgesDS !== 'undefined') {{
    const origNodeStyles = new Map();
    nodesDS.forEach(n => {{
      origNodeStyles.set(n.id, {{
        color: n.color,
        font: n.font ? Object.assign({{}}, n.font) : {{ size: 0, color: '#ffffff' }},
        opacity: 1.0,
      }});
    }});

    function applyFocus(centerId) {{
      const connectedNodes = new Set(network.getConnectedNodes(centerId));
      connectedNodes.add(centerId);
      const connectedEdges = new Set(network.getConnectedEdges(centerId));

      const nodeUpdates = [];
      nodesDS.forEach(n => {{
        const orig = origNodeStyles.get(n.id);
        if (connectedNodes.has(n.id)) {{
          const f = Object.assign({{}}, orig.font);
          if (!f.size || f.size < 11) f.size = 11;
          nodeUpdates.push({{ id: n.id, opacity: 1.0, color: orig.color, font: f }});
        }} else {{
          const f = Object.assign({{}}, orig.font, {{ color: 'rgba(148,163,184,0.18)' }});
          nodeUpdates.push({{ id: n.id, opacity: 0.14, font: f }});
        }}
      }});
      nodesDS.update(nodeUpdates);

      const edgeUpdates = [];
      edgesDS.forEach(e => {{
        if (connectedEdges.has(e.id)) {{
          edgeUpdates.push({{ id: e.id, color: {{ opacity: 0.95 }}, width: 2.8 }});
        }} else {{
          edgeUpdates.push({{ id: e.id, color: {{ opacity: 0.08 }}, width: 1 }});
        }}
      }});
      edgesDS.update(edgeUpdates);
    }}

    function clearFocus() {{
      const nodeUpdates = [];
      nodesDS.forEach(n => {{
        const orig = origNodeStyles.get(n.id);
        if (orig) nodeUpdates.push({{ id: n.id, opacity: 1.0, color: orig.color, font: orig.font }});
      }});
      nodesDS.update(nodeUpdates);

      const edgeUpdates = [];
      edgesDS.forEach(e => edgeUpdates.push({{ id: e.id, color: {{ opacity: 0.7 }}, width: 2 }}));
      edgesDS.update(edgeUpdates);
    }}

    network.on('selectNode', params => {{
      if (params.nodes && params.nodes.length) applyFocus(params.nodes[0]);
    }});
    network.on('deselectNode', () => clearFocus());

    let allLabelsOn = false;
    let hierarchicalOn = false;
    const btnFit = document.getElementById('gqb-fit');
    const btnLabels = document.getElementById('gqb-labels');
    const btnLayout = document.getElementById('gqb-layout');
    const btnClear = document.getElementById('gqb-clear');

    if (btnFit) btnFit.addEventListener('click', () => network.fit({{ animation: {{ duration: 400 }} }}));
    if (btnClear) btnClear.addEventListener('click', () => {{ network.unselectAll(); clearFocus(); }});
    if (btnLabels) btnLabels.addEventListener('click', () => {{
      allLabelsOn = !allLabelsOn;
      btnLabels.classList.toggle('active', allLabelsOn);
      const updates = [];
      nodesDS.forEach(n => {{
        const orig = origNodeStyles.get(n.id);
        const f = Object.assign({{}}, orig.font);
        f.size = allLabelsOn ? Math.max(11, f.size || 11) : orig.font.size;
        updates.push({{ id: n.id, font: f }});
      }});
      nodesDS.update(updates);
    }});
    if (btnLayout) btnLayout.addEventListener('click', () => {{
      hierarchicalOn = !hierarchicalOn;
      btnLayout.classList.toggle('active', hierarchicalOn);
      btnLayout.textContent = hierarchicalOn ? '🏛 Jerárquico' : '🌿 Orgánico';
      if (hierarchicalOn) {{
        network.setOptions({{
          layout: {{ hierarchical: {{ enabled: true, direction: 'UD', sortMethod: 'hubsize', nodeSpacing: 145, levelSeparation: 145 }} }},
          physics: {{ enabled: false }},
        }});
      }} else {{
        network.setOptions({{
          layout: {{ hierarchical: false }},
          physics: {{ enabled: true }},
        }});
      }}
      network.fit({{ animation: {{ duration: 400 }} }});
    }});
  }}
}})();
</script>
{MARKER_END}"""


def main() -> None:
    docs = load_wiki_docs(WIKI_DIR)
    diagrams = load_archify_diagrams(WIKI_DIR)
    with open(HTML_PATH, encoding="utf-8") as f:
        html = f.read()

    # Remove previous injection if present
    if MARKER_START in html and MARKER_END in html:
        start = html.index(MARKER_START)
        end = html.index(MARKER_END) + len(MARKER_END)
        html = html[:start] + html[end:]

    injection = build_injection(docs, diagrams)
    if "</body>" in html:
        html = html.replace("</body>", injection + "\n</body>", 1)
    else:
        html = html + "\n" + injection

    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(html)

    print(
        f"Injected {len(docs)} Markdown docs + {len(diagrams)} Archify diagrams "
        f"into {HTML_PATH} ({os.path.getsize(HTML_PATH):,} bytes)"
    )


if __name__ == "__main__":
    main()
