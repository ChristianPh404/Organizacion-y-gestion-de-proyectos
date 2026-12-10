// build_bundle.js - Empaqueta los bancos JSON y js/app.js en js/app.bundle.js (autónomo file:// y http://)
import fs from 'fs';
import path from 'path';

const root = path.resolve('.');
const t1_6 = JSON.parse(fs.readFileSync(path.join(root, 'data/proyectos_t1_t6.json'), 'utf8'));
const t7_14 = JSON.parse(fs.readFileSync(path.join(root, 'data/proyectos_t7_t14.json'), 'utf8'));
const allQuestions = [...t1_6, ...t7_14];
const appCode = fs.readFileSync(path.join(root, 'js/app.js'), 'utf8');

const bundle = `// js/app.bundle.js - Bundle autónomo para tutor-proyectos (file:// y http://)
(function () {
  'use strict';
  window.__TUTOR_PROYECTOS_DATA__ = ${JSON.stringify(allQuestions)};
${appCode}
})();
`;

const outPath = path.join(root, 'js/app.bundle.js');
fs.writeFileSync(outPath, bundle, 'utf8');
console.log(`[OK] Bundle generado: ${outPath} (${(bundle.length / 1024).toFixed(1)} KB)`);
console.log(`[OK] Preguntas totales: ${allQuestions.length} (T1-T6=${t1_6.length}, T7-T14=${t7_14.length})`);
