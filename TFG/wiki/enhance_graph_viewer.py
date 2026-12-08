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
    # Also include GRAPH_REPORT.md if present
    rep = os.path.join(wiki_dir, "graphify-out", "GRAPH_REPORT.md")
    if os.path.exists(rep):
        with open(rep, encoding="utf-8") as f:
            docs["GRAPH_REPORT.md"] = f.read()
    return docs


def build_injection(docs: dict[str, str]) -> str:
    docs_json = json.dumps(docs, ensure_ascii=False).replace("</", "<\\/")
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
</style>

<div id="graph-quick-bar">
  <button id="gqb-fit" type="button" title="Centrar todo el grafo">⌖ Centrar</button>
  <button id="gqb-labels" type="button" title="Mostrar u ocultar todas las etiquetas">🏷 Etiquetas</button>
  <button id="gqb-layout" type="button" title="Alternar vista orgánica / jerárquica">🌿 Orgánico</button>
  <button id="gqb-clear" type="button" title="Limpiar selección y modo foco">✕ Limpiar foco</button>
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
    // Markdown links to local .md files
    out = out.replace(/\\[([^\\]]+)\\]\\(([^)]+)\\)/g, function(_, text, href) {{
      const clean = href.split('#')[0].split('/').pop();
      if (window.WIKI_DOCS[clean]) {{
        return '<a class="wiki-md-link" data-doc="' + escHtml(clean) + '">' + text + '</a>';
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
  }}
  attachLeftResizer(drawerEl, document.getElementById('wiki-drawer-resizer'), 320, 0.92, null);

  document.addEventListener('keydown', e => {{
    if (e.key === 'Escape') drawerEl.classList.remove('open');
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
    with open(HTML_PATH, encoding="utf-8") as f:
        html = f.read()

    # Remove previous injection if present
    if MARKER_START in html and MARKER_END in html:
        start = html.index(MARKER_START)
        end = html.index(MARKER_END) + len(MARKER_END)
        html = html[:start] + html[end:]

    injection = build_injection(docs)
    if "</body>" in html:
        html = html.replace("</body>", injection + "\n</body>", 1)
    else:
        html = html + "\n" + injection

    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Injected {len(docs)} Markdown docs into {HTML_PATH} ({os.path.getsize(HTML_PATH):,} bytes)")


if __name__ == "__main__":
    main()
