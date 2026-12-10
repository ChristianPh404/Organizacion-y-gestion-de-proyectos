// tests/verify_proyectos.js - Verificación integral del banco de Organización y Gestión de Proyectos
import assert from 'assert';
import fs from 'fs';
import path from 'path';

const t1_6 = JSON.parse(fs.readFileSync(path.resolve('data/proyectos_t1_t6.json'), 'utf8'));
const t7_14 = JSON.parse(fs.readFileSync(path.resolve('data/proyectos_t7_t14.json'), 'utf8'));
const all = [...t1_6, ...t7_14];

assert(all.length >= 120, `El banco debe tener al menos 120 preguntas para simulacros de 100 (tiene ${all.length})`);

const ids = new Set();
const topics = new Set();
for (const q of all) {
  assert(!ids.has(q.id), `ID duplicado: ${q.id}`);
  ids.add(q.id);
  topics.add(q.topic);
  assert(q.q && q.q.length > 10, `Pregunta vacía o muy corta: ${q.id}`);
  assert(Array.isArray(q.options) && q.options.length === 4, `La pregunta ${q.id} debe tener exactamente 4 opciones`);
  assert(Number.isInteger(q.answer) && q.answer >= 0 && q.answer < 4, `Índice answer inválido en ${q.id}`);
  assert(q.exp && q.exp.length > 15, `Falta explicación en ${q.id}`);
}

assert.strictEqual(topics.size, 14, `Deben estar cubiertos los 14 temas (hay ${topics.size})`);
console.log(`[OK] Banco verificado: ${all.length} preguntas únicas de 4 opciones repartidas en ${topics.size} temas.`);
