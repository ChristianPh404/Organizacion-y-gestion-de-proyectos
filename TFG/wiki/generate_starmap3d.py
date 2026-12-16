"""
Genera la vista opcional 'Constelación 3D (Star Map)' del Segundo Cerebro en
TFG/wiki/graphify-out/starmap3d.html leyendo graph.json (sin dependencias CORS).
"""
import json
import os

WIKI_DIR = r"F:\universidad\4º\proyectos\Organizacion y gestion de proyectos\TFG\wiki"
GRAPH_JSON = os.path.join(WIKI_DIR, "graphify-out", "graph.json")
OUT_HTML = os.path.join(WIKI_DIR, "graphify-out", "starmap3d.html")

PALETTE = [
    "#38bdf8", "#f59e0b", "#fb7185", "#2dd4bf",
    "#4ade80", "#facc15", "#c084fc", "#f472b6",
    "#60a5fa", "#a3e635",
]


def main() -> None:
    with open(GRAPH_JSON, encoding="utf-8") as f:
        raw = json.load(f)

    nodes_in = raw.get("nodes", [])
    links_in = raw.get("links", raw.get("edges", []))

    deg = {}
    for l in links_in:
        s, t = l.get("source"), l.get("target")
        deg[s] = deg.get(s, 0) + 1
        deg[t] = deg.get(t, 0) + 1

    nodes = []
    for n in nodes_in:
        cid = int(n.get("community", 0) or 0)
        nodes.append({
            "id": n["id"],
            "label": n.get("label", n["id"]),
            "source_file": n.get("source_file", ""),
            "community": cid,
            "color": PALETTE[cid % len(PALETTE)],
            "val": max(2, min(14, 2 + deg.get(n["id"], 1) * 1.15)),
            "degree": deg.get(n["id"], 0),
        })

    node_ids = {n["id"] for n in nodes}
    links = [
        {
            "source": l["source"],
            "target": l["target"],
            "relation": l.get("relation", ""),
        }
        for l in links_in
        if l.get("source") in node_ids and l.get("target") in node_ids
    ]

    data_json = json.dumps({"nodes": nodes, "links": links}, ensure_ascii=False).replace("</", "<\\/")

    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Constelación 3D (Star Map) — Segundo Cerebro TFG</title>
  <script src="https://unpkg.com/three@0.158.0/build/three.min.js"></script>
  <script src="https://unpkg.com/3d-force-graph@1.73.3/dist/3d-force-graph.min.js"></script>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: #030712; color: #e2e8f0; overflow: hidden;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }}
    #starfield {{ width: 100vw; height: 100vh; }}
    #hud-top {{
      position: fixed; top: 12px; left: 12px; right: 12px; z-index: 20;
      display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px;
      pointer-events: none;
    }}
    .hud-box {{
      pointer-events: auto; display: flex; align-items: center; gap: 8px; flex-wrap: wrap;
      background: rgba(15, 23, 42, 0.84); backdrop-filter: blur(8px);
      border: 1px solid #334155; border-radius: 10px; padding: 7px 12px;
      box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    }}
    .hud-title {{ font-size: 13px; font-weight: 700; color: #93c5fd; }}
    .hud-sub {{ font-size: 11px; color: #94a3b8; }}
    .btn {{
      cursor: pointer; border: 1px solid #475569; background: #1e293b; color: #e2e8f0;
      border-radius: 7px; padding: 5px 10px; font-size: 11.5px; font-weight: 600;
      text-decoration: none; transition: all 0.15s ease;
    }}
    .btn:hover {{ border-color: #60a5fa; background: #334155; color: #93c5fd; }}
    .btn.active {{ background: rgba(56, 189, 248, 0.22); border-color: #38bdf8; color: #7dd3fc; }}
    #search-star {{
      background: #0f172a; border: 1px solid #475569; color: #f8fafc;
      border-radius: 7px; padding: 5px 9px; font-size: 12px; width: 200px; outline: none;
    }}
    #search-star:focus {{ border-color: #38bdf8; }}
    #node-card {{
      position: fixed; right: 14px; bottom: 14px; width: 320px; max-width: 90vw; z-index: 25;
      background: rgba(15, 23, 42, 0.92); backdrop-filter: blur(10px);
      border: 1px solid #334155; border-radius: 10px; padding: 12px 14px;
      box-shadow: 0 16px 40px rgba(0,0,0,0.65); display: none;
    }}
    #node-card.open {{ display: block; }}
    #nc-title {{ font-size: 13.5px; font-weight: 700; color: #f8fafc; margin-bottom: 4px; }}
    #nc-meta {{ font-size: 11.5px; color: #94a3b8; margin-bottom: 10px; line-height: 1.5; }}
    #nc-actions {{ display: flex; gap: 6px; flex-wrap: wrap; }}
  </style>
</head>
<body>
  <div id="starfield"></div>

  <div id="hud-top">
    <div class="hud-box">
      <span class="hud-title">✨ Constelación 3D — Segundo Cerebro TFG</span>
      <span class="hud-sub">{len(nodes)} nodos · {len(links)} enlaces</span>
    </div>
    <div class="hud-box">
      <input id="search-star" type="text" placeholder="Buscar nodo o archivo..." autocomplete="off" />
      <button id="btn-orbit" class="btn active" type="button">⟳ Auto-órbita</button>
      <button id="btn-reset" class="btn" type="button">⌖ Centrar</button>
      <a class="btn" href="graph.html">⬅ Volver a Grafo 2D</a>
    </div>
  </div>

  <div id="node-card">
    <div id="nc-title">Nodo</div>
    <div id="nc-meta"></div>
    <div id="nc-actions">
      <a id="nc-open2d" class="btn" href="graph.html">📄 Abrir en Segundo Cerebro</a>
      <button id="nc-close" class="btn" type="button">Cerrar</button>
    </div>
  </div>

  <script>
    const GRAPH_DATA = {data_json};
    let autoOrbit = true;
    let angle = 0;

    const Graph = ForceGraph3D()(document.getElementById('starfield'))
      .graphData(GRAPH_DATA)
      .backgroundColor('#030712')
      .nodeLabel(n => `<div style="background:#0f172a;border:1px solid #334155;padding:5px 8px;border-radius:6px;font-size:12px;"><b>${{n.label}}</b><br><span style="color:#94a3b8;font-size:10.5px;">${{n.source_file || 'Hub'}} · ${{n.degree}} enlaces</span></div>`)
      .nodeColor(n => n.color)
      .nodeVal(n => n.val)
      .nodeOpacity(0.95)
      .linkColor(() => 'rgba(148, 163, 184, 0.28)')
      .linkWidth(0.7)
      .linkDirectionalParticles(2)
      .linkDirectionalParticleSpeed(0.0045)
      .linkDirectionalParticleWidth(1.4)
      .onNodeClick(node => {{
        autoOrbit = false;
        document.getElementById('btn-orbit').classList.remove('active');
        const dist = 120;
        const distRatio = 1 + dist / Math.hypot(node.x || 1, node.y || 1, node.z || 1);
        Graph.cameraPosition(
          {{ x: node.x * distRatio, y: node.y * distRatio, z: node.z * distRatio }},
          node,
          900
        );
        document.getElementById('nc-title').textContent = node.label;
        document.getElementById('nc-meta').innerHTML =
          `Archivo fuente: <code style="color:#7dd3fc">${{node.source_file || 'Hub conceptual'}}</code><br>` +
          `Conexiones directas: <b>${{node.degree}}</b> · Comunidad #${{node.community}}`;
        document.getElementById('node-card').classList.add('open');
      }});

    // Fondo estelar 3D
    const scene = Graph.scene();
    const starGeo = new THREE.BufferGeometry();
    const starPos = new Float32Array(2200 * 3);
    for (let i = 0; i < starPos.length; i++) starPos[i] = (Math.random() - 0.5) * 2600;
    starGeo.setAttribute('position', new THREE.BufferAttribute(starPos, 3));
    const starMat = new THREE.PointsMaterial({{ color: 0x94a3b8, size: 1.4, transparent: true, opacity: 0.65 }});
    scene.add(new THREE.Points(starGeo, starMat));

    setInterval(() => {{
      if (!autoOrbit) return;
      angle += 0.004;
      Graph.cameraPosition({{ x: 420 * Math.sin(angle), y: 120 * Math.sin(angle * 0.5), z: 420 * Math.cos(angle) }});
    }}, 30);

    document.getElementById('btn-orbit').addEventListener('click', e => {{
      autoOrbit = !autoOrbit;
      e.currentTarget.classList.toggle('active', autoOrbit);
    }});
    document.getElementById('btn-reset').addEventListener('click', () => {{
      Graph.zoomToFit(700, 40);
    }});
    document.getElementById('nc-close').addEventListener('click', () => {{
      document.getElementById('node-card').classList.remove('open');
    }});
    document.getElementById('search-star').addEventListener('keydown', e => {{
      if (e.key !== 'Enter') return;
      const q = e.target.value.trim().toLowerCase();
      if (!q) return;
      const found = GRAPH_DATA.nodes.find(n =>
        n.label.toLowerCase().includes(q) || (n.source_file || '').toLowerCase().includes(q)
      );
      if (found) {{
        autoOrbit = false;
        document.getElementById('btn-orbit').classList.remove('active');
        const dist = 120;
        const distRatio = 1 + dist / Math.hypot(found.x || 1, found.y || 1, found.z || 1);
        Graph.cameraPosition(
          {{ x: found.x * distRatio, y: found.y * distRatio, z: found.z * distRatio }},
          found,
          900
        );
        document.getElementById('nc-title').textContent = found.label;
        document.getElementById('nc-meta').innerHTML =
          `Archivo fuente: <code style="color:#7dd3fc">${{found.source_file || 'Hub conceptual'}}</code><br>` +
          `Conexiones directas: <b>${{found.degree}}</b> · Comunidad #${{found.community}}`;
        document.getElementById('node-card').classList.add('open');
      }}
    }});
  </script>
</body>
</html>
"""
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Generated 3D Star Map at {OUT_HTML} ({os.path.getsize(OUT_HTML):,} bytes)")


if __name__ == "__main__":
    main()
