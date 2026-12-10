// js/app.js - Lógica completa de tutor-proyectos (Simulacro 100 preg., Práctica por temas, Repaso de fallos y Progreso)
const STORAGE_KEY = 'tutor_proyectos_profile_v1';

function shuffle(arr) {
  const a = arr.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

function loadProfile() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) return JSON.parse(raw);
  } catch (_) {}
  return { answered: 0, correct: 0, byTopic: {}, missedIds: [], examHistory: [] };
}

function saveProfile(p) {
  try { localStorage.setItem(STORAGE_KEY, JSON.stringify(p)); } catch (_) {}
}

function recordAnswer(profile, q, isCorrect) {
  profile.answered++;
  if (isCorrect) profile.correct++;
  if (!profile.byTopic[q.topic]) profile.byTopic[q.topic] = { ok: 0, total: 0 };
  profile.byTopic[q.topic].total++;
  if (isCorrect) {
    profile.byTopic[q.topic].ok++;
    profile.missedIds = profile.missedIds.filter((id) => id !== q.id);
  } else if (!profile.missedIds.includes(q.id)) {
    profile.missedIds.push(q.id);
  }
  saveProfile(profile);
}

function fmtTime(sec) {
  const h = Math.floor(sec / 3600);
  const m = Math.floor((sec % 3600) / 60);
  const s = sec % 60;
  return `${h > 0 ? String(h).padStart(2, '0') + ':' : ''}${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}

function initTutorProyectos() {
  const ALL_Q = window.__TUTOR_PROYECTOS_DATA__ || [];
  const TOPICS = Array.from(new Set(ALL_Q.map((q) => q.topic)));
  const profile = loadProfile();
  const letters = ['A', 'B', 'C', 'D'];

  let activeTab = 'exam';

  // Estado Simulacro Oficial
  let examState = null;
  let examTimer = null;

  // Estado Práctica por Temas
  let prState = {
    filter: 'all',
    batchSize: 20,
    penalty: '1/4',
    instant: true,
    batch: [],
    answers: new Map(),
    submitted: false
  };

  // Estado Repaso Fallos
  let mkAnswers = new Map();

  function stopExamTimer() {
    if (examTimer) clearInterval(examTimer);
    examTimer = null;
  }

  function renderNav() {
    const nav = document.getElementById('main-nav');
    const tabs = [
      { id: 'exam', label: '🎓 Simulacro Oficial (100 preg.)', exam: true },
      { id: 'practice', label: `📝 Práctica por Temas (${ALL_Q.length})` },
      { id: 'mistakes', label: `🔁 Repaso de Fallos (${profile.missedIds.length})` },
      { id: 'profile', label: '📊 Progreso por Tema' }
    ];
    nav.innerHTML = tabs.map((t) =>
      `<button class="nav-btn ${t.exam ? 'exam-btn' : ''} ${activeTab === t.id ? 'active' : ''}" data-tab="${t.id}">${t.label}</button>`
    ).join('');
    nav.querySelectorAll('.nav-btn').forEach((b) => {
      b.addEventListener('click', () => switchTab(b.dataset.tab));
    });
  }

  function switchTab(tabId) {
    activeTab = tabId;
    renderNav();
    ['exam', 'practice', 'mistakes', 'profile'].forEach((id) => {
      document.getElementById(`tab-${id}`).style.display = id === tabId ? 'block' : 'none';
    });
    if (tabId === 'exam') renderExam();
    if (tabId === 'practice') renderPractice();
    if (tabId === 'mistakes') renderMistakes();
    if (tabId === 'profile') renderProfile();
  }

  // ===================== 1. SIMULACRO OFICIAL (100 PREGUNTAS) =====================
  function buildBalancedExam(n) {
    const byTopic = new Map();
    TOPICS.forEach((t) => byTopic.set(t, shuffle(ALL_Q.filter((q) => q.topic === t))));
    const picked = [];
    let added = true;
    while (picked.length < n && added) {
      added = false;
      for (const t of TOPICS) {
        const pool = byTopic.get(t);
        if (pool.length > 0 && picked.length < n) {
          picked.push(pool.pop());
          added = true;
        }
      }
    }
    return shuffle(picked);
  }

  function renderExam() {
    const el = document.getElementById('tab-exam');
    if (!examState) {
      el.innerHTML = `
        <div class="card">
          <div class="card-title">
            <span>🎓 Simulacro de Examen Oficial · Organización y Gestión de Proyectos</span>
            <span class="tag-pill">${ALL_Q.length} preguntas verificadas · 14 Temas</span>
          </div>
          <p class="subtitle" style="margin-bottom:16px;">Reproduce el examen oficial 100% tipo test de la asignatura (habitualmente <strong>100 preguntas</strong> equilibradas de todos los temas). Incluye mapa interactivo de navegación rápida (1–100), marcador de dudas y desglose de aciertos por tema al finalizar.</p>
          <div class="stat-grid">
            <div class="stat-item" style="text-align:left;">
              <label style="font-size:0.75rem; color:#93c5fd; font-weight:700; display:block; margin-bottom:6px;">N.º DE PREGUNTAS</label>
              <select id="ex-count" style="width:100%;">
                <option value="100" selected>100 preguntas (Examen Oficial completo)</option>
                <option value="50">50 preguntas (Medio simulacro)</option>
                <option value="30">30 preguntas (Simulacro rápido)</option>
              </select>
            </div>
            <div class="stat-item" style="text-align:left;">
              <label style="font-size:0.75rem; color:#93c5fd; font-weight:700; display:block; margin-bottom:6px;">PENALIZACIÓN POR FALLO</label>
              <select id="ex-pen" style="width:100%;">
                <option value="1/3">-1/3 por fallo</option>
                <option value="1/4" selected>-1/4 por fallo (4 opciones)</option>
                <option value="0">Sin penalización</option>
              </select>
            </div>
            <div class="stat-item" style="text-align:left;">
              <label style="font-size:0.75rem; color:#93c5fd; font-weight:700; display:block; margin-bottom:6px;">DURACIÓN</label>
              <select id="ex-mins" style="width:100%;">
                <option value="60">60 minutos</option>
                <option value="90" selected>90 minutos</option>
                <option value="120">120 minutos</option>
              </select>
            </div>
          </div>
          <button class="btn btn-warning" id="btn-start-ex" style="font-size:0.95rem; padding:11px 22px;">🚀 Comenzar Simulacro Oficial</button>
        </div>
      `;
      el.querySelector('#btn-start-ex').addEventListener('click', () => {
        const count = Math.min(Number(el.querySelector('#ex-count').value), ALL_Q.length);
        const penStr = el.querySelector('#ex-pen').value;
        const mins = Number(el.querySelector('#ex-mins').value);
        examState = {
          questions: buildBalancedExam(count),
          answers: new Map(),
          flagged: new Set(),
          penStr,
          penalty: penStr === '1/3' ? 1 / 3 : (penStr === '1/4' ? 1 / 4 : 0),
          secondsLeft: mins * 60,
          submitted: false,
          result: null
        };
        stopExamTimer();
        examTimer = setInterval(() => {
          if (!examState || examState.submitted) return;
          examState.secondsLeft--;
          const ck = document.getElementById('ex-clock');
          if (ck) ck.textContent = fmtTime(Math.max(0, examState.secondsLeft));
          if (examState.secondsLeft <= 0) gradeExam();
        }, 1000);
        renderExam();
      });
      return;
    }

    const st = examState;
    let resHtml = '';
    if (st.submitted && st.result) {
      const r = st.result;
      resHtml = `
        <div class="card" style="border-color:${r.grade10 >= 5 ? '#10b981' : '#ef4444'}; background:rgba(${r.grade10 >= 5 ? '16,185,129' : '239,68,68'},0.1);">
          <div class="card-title">
            <span>📊 Nota Final: <strong style="font-size:1.45rem; color:${r.grade10 >= 5 ? '#34d399' : '#fca5a5'};">${r.grade10.toFixed(2)} / 10</strong></span>
            <button class="btn btn-primary" id="btn-ex-new">🔄 Nuevo Simulacro</button>
          </div>
          <div class="stat-grid">
            <div class="stat-item"><div class="stat-num" style="color:#34d399;">${r.hits}</div><div class="stat-label">Aciertos</div></div>
            <div class="stat-item"><div class="stat-num" style="color:#f87171;">${r.misses}</div><div class="stat-label">Fallos (${st.penStr === '0' ? 'sin resta' : '-' + st.penStr})</div></div>
            <div class="stat-item"><div class="stat-num" style="color:#94a3b8;">${r.blanks}</div><div class="stat-label">En blanco</div></div>
            <div class="stat-item"><div class="stat-num">${r.net.toFixed(2)} / ${st.questions.length}</div><div class="stat-label">Puntuación neta</div></div>
          </div>
          <details open>
            <summary style="cursor:pointer; font-weight:700; color:#93c5fd; margin-bottom:8px;">Desglose de resultados por Tema</summary>
            <table class="data-table">
              <thead><tr><th>Tema</th><th>Aciertos</th><th>Fallos</th><th>En blanco</th></tr></thead>
              <tbody>${Object.entries(r.byTopic).map(([t, v]) => `<tr><td>${t}</td><td style="color:#34d399;">${v.h}</td><td style="color:#fca5a5;">${v.m}</td><td>${v.b}</td></tr>`).join('')}</tbody>
            </table>
          </details>
        </div>
      `;
    }

    el.innerHTML = `
      <div class="timer-banner">
        <div>
          <strong>Simulacro Oficial (${st.questions.length} preguntas)</strong>
          <div class="subtitle">Respondidas: ${st.answers.size}/${st.questions.length} · Penalización: ${st.penStr === '0' ? 'Ninguna' : '-' + st.penStr} · Clic en la misma opción para dejar en blanco</div>
        </div>
        <div style="display:flex; align-items:center; gap:10px;">
          <span class="timer-clock" id="ex-clock">${fmtTime(Math.max(0, st.secondsLeft))}</span>
          ${!st.submitted ? '<button class="btn btn-success" id="btn-ex-grade">✅ Corregir Examen</button>' : ''}
          <button class="btn btn-danger" id="btn-ex-exit">Salir</button>
        </div>
      </div>

      ${resHtml}

      <div class="card">
        <div style="font-size:0.82rem; font-weight:700; color:#93c5fd;">Mapa rápido de preguntas (clic para saltar):</div>
        <div class="q-map">
          ${st.questions.map((q, idx) => {
            const cls = ['q-dot'];
            const ch = st.answers.get(q.id);
            if (st.submitted) {
              if (ch !== undefined) cls.push(ch === q.answer ? 'ok' : 'bad');
            } else {
              if (ch !== undefined) cls.push('ans');
              if (st.flagged.has(q.id)) cls.push('flag');
            }
            return `<button class="${cls.join(' ')}" data-jump="${idx}">${idx + 1}</button>`;
          }).join('')}
        </div>
      </div>

      <div id="ex-q-list">
        ${st.questions.map((q, idx) => {
          const ch = st.answers.get(q.id);
          const fl = st.flagged.has(q.id);
          return `
            <div class="mcq-card" id="ex-q-${idx}" data-qid="${q.id}">
              <div class="mcq-header">
                <span><strong>Pregunta ${idx + 1}</strong> · ${q.topic}</span>
                <div style="display:flex; gap:8px; align-items:center;">
                  <span>${q.source || ''}</span>
                  ${!st.submitted ? `<button class="flag-btn ${fl ? 'flagged' : ''}" data-flag="${q.id}">${fl ? '🚩 Dudosa' : '🏳️ Marcar duda'}</button>` : ''}
                </div>
              </div>
              <div class="mcq-q">${q.q}</div>
              <div class="mcq-options">
                ${q.options.map((opt, oi) => {
                  const cls = ['mcq-opt'];
                  if (ch === oi) cls.push('selected');
                  if (st.submitted) {
                    if (oi === q.answer) cls.push('correct');
                    else if (ch === oi && oi !== q.answer) cls.push('wrong');
                  }
                  return `<button class="${cls.join(' ')}" data-oi="${oi}"><strong>${letters[oi]})</strong> ${opt}</button>`;
                }).join('')}
              </div>
              ${st.submitted ? `<div class="mcq-exp"><strong>Justificación:</strong> ${q.exp}</div>` : ''}
            </div>
          `;
        }).join('')}
      </div>
    `;

    el.querySelectorAll('[data-jump]').forEach((b) => {
      b.addEventListener('click', () => {
        const target = document.getElementById(`ex-q-${b.dataset.jump}`);
        if (target) target.scrollIntoView({ behavior: 'smooth', block: 'center' });
      });
    });

    const gBtn = el.querySelector('#btn-ex-grade');
    if (gBtn) gBtn.addEventListener('click', gradeExam);

    const exitFn = () => { stopExamTimer(); examState = null; renderExam(); };
    el.querySelector('#btn-ex-exit').addEventListener('click', exitFn);
    const nBtn = el.querySelector('#btn-ex-new');
    if (nBtn) nBtn.addEventListener('click', exitFn);

    if (!st.submitted) {
      el.querySelectorAll('.flag-btn').forEach((b) => {
        b.addEventListener('click', () => {
          const id = b.dataset.flag;
          if (st.flagged.has(id)) st.flagged.delete(id); else st.flagged.add(id);
          renderExam();
        });
      });
      el.querySelectorAll('.mcq-opt').forEach((b) => {
        b.addEventListener('click', () => {
          const qid = b.closest('.mcq-card').dataset.qid;
          const oi = Number(b.dataset.oi);
          if (st.answers.get(qid) === oi) st.answers.delete(qid);
          else st.answers.set(qid, oi);
          renderExam();
        });
      });
    }
  }

  function gradeExam() {
    if (!examState || examState.submitted) return;
    stopExamTimer();
    const st = examState;
    st.submitted = true;
    let hits = 0, misses = 0, blanks = 0;
    const byTopic = {};
    st.questions.forEach((q) => {
      if (!byTopic[q.topic]) byTopic[q.topic] = { h: 0, m: 0, b: 0 };
      if (!st.answers.has(q.id)) { blanks++; byTopic[q.topic].b++; return; }
      const ok = st.answers.get(q.id) === q.answer;
      recordAnswer(profile, q, ok);
      if (ok) { hits++; byTopic[q.topic].h++; }
      else { misses++; byTopic[q.topic].m++; }
    });
    const net = Math.max(0, hits - misses * st.penalty);
    const grade10 = (net / st.questions.length) * 10;
    st.result = { hits, misses, blanks, net, grade10, byTopic };
    profile.examHistory.unshift({
      date: new Date().toLocaleDateString('es-ES'),
      count: st.questions.length,
      grade10: Number(grade10.toFixed(2)),
      detail: `${hits}✓ / ${misses}✗ / ${blanks} blanco (-${st.penStr})`
    });
    profile.examHistory = profile.examHistory.slice(0, 20);
    saveProfile(profile);
    renderNav();
    renderExam();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  // ===================== 2. PRÁCTICA POR TEMAS =====================
  function buildPracticeBatch() {
    let pool = ALL_Q;
    if (prState.filter === 'ERRATAS') {
      pool = ALL_Q.filter((q) => (q.source || '').includes('Errata') || (q.exp || '').includes('ERRATA'));
    } else if (prState.filter !== 'all') {
      pool = ALL_Q.filter((q) => q.topic === prState.filter);
    }
    prState.batch = shuffle(pool).slice(0, Math.min(prState.batchSize, pool.length));
    prState.answers = new Map();
    prState.submitted = false;
  }

  function renderPractice() {
    const el = document.getElementById('tab-practice');
    if (prState.batch.length === 0) buildPracticeBatch();
    const pen = prState.penalty === '1/3' ? 1 / 3 : (prState.penalty === '1/4' ? 1 / 4 : 0);
    let hits = 0, misses = 0;
    if (prState.instant || prState.submitted) {
      prState.batch.forEach((q) => {
        if (!prState.answers.has(q.id)) return;
        if (prState.answers.get(q.id) === q.answer) hits++; else misses++;
      });
    }
    const net = Math.max(0, hits - misses * pen);
    const grade10 = prState.batch.length > 0 ? (net / prState.batch.length) * 10 : 0;

    el.innerHTML = `
      <div class="card">
        <div class="card-title">
          <span>📝 Banco de Práctica por Temas · Organización y Gestión de Proyectos</span>
          <span class="tag-pill">${ALL_Q.length} preguntas auditadas</span>
        </div>
        <div class="controls-bar">
          <div class="control-item">
            <label>Tema:</label>
            <select id="pr-filter">
              <option value="all">Todos los temas (${ALL_Q.length})</option>
              <option value="ERRATAS" ${prState.filter === 'ERRATAS' ? 'selected' : ''}>⚠️ Solo Erratas Wuolah Corregidas</option>
              ${TOPICS.map((t) => `<option value="${t}" ${prState.filter === t ? 'selected' : ''}>${t}</option>`).join('')}
            </select>
          </div>
          <div class="control-item">
            <label>Tanda:</label>
            <select id="pr-size">
              ${[10, 20, 40, 100, 999].map((n) => `<option value="${n}" ${prState.batchSize === n ? 'selected' : ''}>${n === 999 ? 'Todas' : n}</option>`).join('')}
            </select>
          </div>
          <div class="control-item">
            <label>Penalización:</label>
            <select id="pr-pen">
              <option value="1/4" ${prState.penalty === '1/4' ? 'selected' : ''}>-1/4</option>
              <option value="1/3" ${prState.penalty === '1/3' ? 'selected' : ''}>-1/3</option>
              <option value="0" ${prState.penalty === '0' ? 'selected' : ''}>Sin resta</option>
            </select>
          </div>
          <div class="control-item">
            <label>Modo:</label>
            <select id="pr-inst">
              <option value="1" ${prState.instant ? 'selected' : ''}>Estudio (inmediata)</option>
              <option value="0" ${!prState.instant ? 'selected' : ''}>Tanda (al final)</option>
            </select>
          </div>
          <button class="btn btn-primary" id="pr-new">🔀 Nueva tanda</button>
          ${!prState.instant ? '<button class="btn btn-success" id="pr-sub">✅ Corregir tanda</button>' : ''}
        </div>
        <div style="display:flex; gap:16px; flex-wrap:wrap; font-size:0.86rem; color:var(--text-muted);">
          <span>Respondidas: <strong style="color:#fff;">${prState.answers.size}/${prState.batch.length}</strong></span>
          <span>Aciertos: <strong style="color:#34d399;">${hits}</strong></span>
          <span>Fallos: <strong style="color:#f87171;">${misses}</strong></span>
          <span>Nota neta: <strong style="color:#60a5fa;">${grade10.toFixed(2)} / 10</strong></span>
        </div>
      </div>

      <div>
        ${prState.batch.map((q, idx) => {
          const ch = prState.answers.get(q.id);
          const show = prState.instant ? (ch !== undefined) : prState.submitted;
          return `
            <div class="mcq-card" data-qid="${q.id}">
              <div class="mcq-header"><span><strong>#${idx + 1}</strong> · ${q.topic}</span><span>${q.source || ''}</span></div>
              <div class="mcq-q">${q.q}</div>
              <div class="mcq-options">
                ${q.options.map((opt, oi) => {
                  const cls = ['mcq-opt'];
                  if (ch === oi) cls.push('selected');
                  if (show) {
                    if (oi === q.answer) cls.push('correct');
                    else if (ch === oi && oi !== q.answer) cls.push('wrong');
                  }
                  return `<button class="${cls.join(' ')}" data-oi="${oi}"><strong>${letters[oi]})</strong> ${opt}</button>`;
                }).join('')}
              </div>
              ${show ? `<div class="mcq-exp"><strong>Justificación:</strong> ${q.exp}</div>` : ''}
            </div>
          `;
        }).join('')}
      </div>
    `;

    el.querySelector('#pr-filter').addEventListener('change', (e) => { prState.filter = e.target.value; buildPracticeBatch(); renderPractice(); });
    el.querySelector('#pr-size').addEventListener('change', (e) => { prState.batchSize = Number(e.target.value); buildPracticeBatch(); renderPractice(); });
    el.querySelector('#pr-pen').addEventListener('change', (e) => { prState.penalty = e.target.value; renderPractice(); });
    el.querySelector('#pr-inst').addEventListener('change', (e) => { prState.instant = e.target.value === '1'; prState.answers.clear(); prState.submitted = false; renderPractice(); });
    el.querySelector('#pr-new').addEventListener('click', () => { buildPracticeBatch(); renderPractice(); });

    const sub = el.querySelector('#pr-sub');
    if (sub) {
      sub.addEventListener('click', () => {
        prState.submitted = true;
        prState.batch.forEach((q) => {
          if (prState.answers.has(q.id)) recordAnswer(profile, q, prState.answers.get(q.id) === q.answer);
        });
        renderNav();
        renderPractice();
      });
    }

    el.querySelectorAll('.mcq-opt').forEach((b) => {
      b.addEventListener('click', () => {
        const qid = b.closest('.mcq-card').dataset.qid;
        const oi = Number(b.dataset.oi);
        const q = prState.batch.find((x) => x.id === qid);
        if (!q) return;
        if (prState.instant && prState.answers.has(qid)) return;
        if (!prState.instant && prState.submitted) return;
        if (prState.answers.get(qid) === oi && !prState.instant) {
          prState.answers.delete(qid);
        } else {
          prState.answers.set(qid, oi);
          if (prState.instant) { recordAnswer(profile, q, oi === q.answer); renderNav(); }
        }
        renderPractice();
      });
    });
  }

  // ===================== 3. REPASO DE FALLOS =====================
  function renderMistakes() {
    const el = document.getElementById('tab-mistakes');
    const missedQs = ALL_Q.filter((q) => profile.missedIds.includes(q.id));
    if (missedQs.length === 0) {
      el.innerHTML = `
        <div class="card">
          <div class="card-title"><span>🔁 Repaso Inteligente de Fallos</span><span class="tag-pill">0 fallos pendientes</span></div>
          <p class="subtitle">¡Excelente! No tienes preguntas falladas pendientes de repasar. Cada vez que falles una pregunta en Práctica o en un Simulacro, aparecerá aquí automáticamente hasta que la aciertes.</p>
        </div>
      `;
      return;
    }

    el.innerHTML = `
      <div class="card">
        <div class="card-title">
          <span>🔁 Repaso de Preguntas Falladas (${missedQs.length} pendientes)</span>
          <button class="btn btn-secondary" id="mk-clear-view">🔄 Reiniciar vista</button>
        </div>
        <p class="subtitle">Cuando aciertes una pregunta aquí, saldrá automáticamente de tu lista de fallos pendientes.</p>
      </div>
      ${missedQs.map((q, idx) => {
        const ch = mkAnswers.get(q.id);
        const show = ch !== undefined;
        return `
          <div class="mcq-card" data-qid="${q.id}">
            <div class="mcq-header"><span><strong>Fallo #${idx + 1}</strong> · ${q.topic}</span><span>${q.source || ''}</span></div>
            <div class="mcq-q">${q.q}</div>
            <div class="mcq-options">
              ${q.options.map((opt, oi) => {
                const cls = ['mcq-opt'];
                if (ch === oi) cls.push('selected');
                if (show) {
                  if (oi === q.answer) cls.push('correct');
                  else if (ch === oi && oi !== q.answer) cls.push('wrong');
                }
                return `<button class="${cls.join(' ')}" data-oi="${oi}"><strong>${letters[oi]})</strong> ${opt}</button>`;
              }).join('')}
            </div>
            ${show ? `<div class="mcq-exp"><strong>Justificación:</strong> ${q.exp}</div>` : ''}
          </div>
        `;
      }).join('')}
    `;

    el.querySelector('#mk-clear-view').addEventListener('click', () => { mkAnswers.clear(); renderMistakes(); });
    el.querySelectorAll('.mcq-opt').forEach((b) => {
      b.addEventListener('click', () => {
        const qid = b.closest('.mcq-card').dataset.qid;
        if (mkAnswers.has(qid)) return;
        const oi = Number(b.dataset.oi);
        const q = ALL_Q.find((x) => x.id === qid);
        mkAnswers.set(qid, oi);
        if (q) { recordAnswer(profile, q, oi === q.answer); renderNav(); }
        renderMistakes();
      });
    });
  }

  // ===================== 4. PROGRESO POR TEMA =====================
  function renderProfile() {
    const el = document.getElementById('tab-profile');
    const rate = profile.answered > 0 ? Math.round((profile.correct / profile.answered) * 100) : 0;
    const topicRows = TOPICS.map((t) => {
      const st = profile.byTopic[t] || { ok: 0, total: 0 };
      const pct = st.total > 0 ? Math.round((st.ok / st.total) * 100) : 0;
      return `<tr>
        <td>${t}</td>
        <td>${st.ok} / ${st.total}</td>
        <td><span class="bar-bg"><span class="bar-fill" style="width:${pct}%; background:${pct >= 70 ? '#10b981' : (pct >= 50 ? '#f59e0b' : '#ef4444')};"></span></span>${st.total > 0 ? pct + '%' : '—'}</td>
      </tr>`;
    }).join('');

    el.innerHTML = `
      <div class="card">
        <div class="card-title">
          <span>📊 Rendimiento Global · Organización y Gestión de Proyectos</span>
          <button class="btn btn-danger" id="btn-reset-p">Reiniciar progreso</button>
        </div>
        <div class="stat-grid">
          <div class="stat-item"><div class="stat-num">${profile.correct}/${profile.answered}</div><div class="stat-label">Preguntas acertadas (${rate}%)</div></div>
          <div class="stat-item"><div class="stat-num" style="color:#f59e0b;">${profile.missedIds.length}</div><div class="stat-label">Fallos pendientes de repaso</div></div>
          <div class="stat-item"><div class="stat-num">${profile.examHistory.length}</div><div class="stat-label">Simulacros completados</div></div>
        </div>
        <table class="data-table">
          <thead><tr><th>Tema</th><th>Aciertos / Intentos</th><th>Precisión</th></tr></thead>
          <tbody>${topicRows}</tbody>
        </table>
      </div>

      <div class="card">
        <div class="card-title">Historial de Simulacros Oficiales</div>
        ${profile.examHistory.length === 0
          ? '<p class="subtitle">Todavía no has completado ningún simulacro de 100 preguntas.</p>'
          : `<table class="data-table">
              <thead><tr><th>Fecha</th><th>Preguntas</th><th>Nota / 10</th><th>Desglose</th></tr></thead>
              <tbody>${profile.examHistory.map((h) => `<tr><td>${h.date}</td><td>${h.count}</td><td><strong style="color:${h.grade10 >= 5 ? '#34d399' : '#fca5a5'};">${h.grade10.toFixed(2)}</strong></td><td>${h.detail}</td></tr>`).join('')}</tbody>
            </table>`}
      </div>
    `;

    el.querySelector('#btn-reset-p').addEventListener('click', () => {
      if (confirm('¿Seguro que quieres borrar tu historial de progreso y fallos?')) {
        localStorage.removeItem(STORAGE_KEY);
        location.reload();
      }
    });
  }

  switchTab('exam');
}

document.addEventListener('DOMContentLoaded', initTutorProyectos);
