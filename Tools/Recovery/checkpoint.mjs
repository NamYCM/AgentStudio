#!/usr/bin/env node
import fs from 'node:fs/promises';
import path from 'node:path';
import { parseArgs } from 'node:util';

const help = `Checkpoint helper (Node.js, no model/API calls)
write --document-root PATH --task-dir PATH --assignment ID   Read checkpoint JSON from stdin.
show  --document-root PATH --task-dir PATH --assignment ID   Read one checkpoint.
Writes Checkpoints/ID.json atomically. Expected revision is required in stdin (0 for new).
See the bundled README for fields and checkpoint rules. Never executes checkpoint text.
`;
const text = (v, name) => { if (typeof v !== 'string' || !v.trim()) throw Error(`${name} must be a nonempty string`); };
const list = (v, name) => { if (!Array.isArray(v) || v.some(x => typeof x !== 'string' || !x.trim())) throw Error(`${name} must be an array of nonempty strings`); };
function validate(v) {
  for (const key of ['taskId', 'assignmentId', 'role', 'agentId', 'sessionId', 'nextAction']) text(v[key], key);
  for (const key of ['references', 'verified', 'savedUnverified', 'remaining', 'ownedPaths', 'pendingOperations']) list(v[key], key);
  if (!['working', 'submitted', 'interrupted', 'blocked'].includes(v.state)) throw Error('invalid checkpoint state');
  if (!Number.isSafeInteger(v.revision) || v.revision < 0) throw Error('expected revision must be a nonnegative integer');
  const allowed = new Set(['schemaVersion','updatedAt','taskId','assignmentId','role','agentId','sessionId','state','revision','nextAction','references','verified','savedUnverified','remaining','ownedPaths','pendingOperations']);
  if (Object.keys(v).some(k => !allowed.has(k))) throw Error('unknown checkpoint field');
}
async function main() {
  const { positionals, values: v } = parseArgs({ allowPositionals: true, options: {
    'document-root': { type: 'string' }, 'task-dir': { type: 'string' }, assignment: { type: 'string' }, help: { type: 'boolean' }
  }});
  if (v.help || !positionals.length) { process.stdout.write(help); return; }
  const command = positionals[0];
  if (!['write','show'].includes(command) || positionals.length !== 1) throw Error('use write or show');
  for (const key of ['document-root','task-dir','assignment']) text(v[key], key);
  if (!/^[A-Za-z0-9][A-Za-z0-9_-]{0,95}$/.test(v.assignment) || /^(con|prn|aux|nul|com[1-9]|lpt[1-9])$/i.test(v.assignment)) throw Error('assignment must be a portable ID (letters/digits/_/-; not a reserved filename)');
  const root = await fs.realpath(path.resolve(v['document-root']));
  const task = path.resolve(v['task-dir']);
  const inside = p => { const r = path.relative(root,p); if (r === '..' || r.startsWith(`..${path.sep}`) || path.isAbsolute(r)) throw Error('checkpoint must stay inside document root'); };
  inside(task);
  async function safe(p) {
    inside(p);
    let current = root;
    for (const part of path.relative(root,p).split(path.sep).filter(Boolean)) {
      current = path.join(current,part);
      try { if ((await fs.lstat(current)).isSymbolicLink()) throw Error('checkpoint path must not cross symlinks or junctions'); }
      catch (e) { if (e.code !== 'ENOENT') throw e; }
    }
    return p;
  }
  if (!(await fs.stat(await safe(task))).isDirectory()) throw Error('task directory must exist');
  const dir = await safe(path.join(task,'Checkpoints'));
  const file = await safe(path.join(dir,`${v.assignment}.json`));
  async function load() {
    const raw = await fs.readFile(await safe(file),'utf8');
    if (Buffer.byteLength(raw) > 16384) throw Error('checkpoint too large; use references');
    const saved = JSON.parse(raw); validate(saved);
    if (saved.schemaVersion !== 1 || saved.assignmentId !== v.assignment || !Number.isFinite(Date.parse(saved.updatedAt))) throw Error('invalid saved checkpoint');
    return saved;
  }
  if (command === 'show') { process.stdout.write(JSON.stringify(await load())+'\n'); return; }
  process.stdin.setEncoding('utf8');
  let raw = '';
  for await (const chunk of process.stdin) { raw += chunk; if (Buffer.byteLength(raw) > 16384) throw Error('checkpoint too large; use references'); }
  const data = JSON.parse(raw); validate(data);
  if (data.assignmentId !== v.assignment) throw Error('assignment argument must match checkpoint');
  await fs.mkdir(dir,{recursive:true});
  const lockPath = await safe(file+'.lock');
  let lock;
  try { lock = await fs.open(lockPath,'wx'); }
  catch (e) { if(e.code==='EEXIST') throw Error('checkpoint locked; establish writer liveness before reconciling the exact stale lock'); throw e; }
  const temporary = await safe(file+`.${process.pid}.tmp`);
  try {
    let previous;
    try { previous = await load(); } catch(e) { if(e.code !== 'ENOENT') throw e; }
    if ((previous?.revision ?? 0) !== data.revision) throw Error('stale checkpoint revision; reconcile before retry');
    if (previous && ['taskId','assignmentId','role','agentId','sessionId'].some(k=>previous[k]!==data[k])) throw Error('checkpoint owner/identity changed; successor requires its own assignment');
    const saved = { ...data, schemaVersion:1, revision:data.revision+1, updatedAt:new Date().toISOString() };
    const serialized = JSON.stringify(saved,null,2)+'\n';
    if (Buffer.byteLength(serialized) > 16384) throw Error('checkpoint too large; use references');
    const handle = await fs.open(temporary,'wx');
    try { await handle.writeFile(serialized); await handle.sync(); } finally { await handle.close(); }
    await safe(file); await fs.rename(temporary,file);
    process.stdout.write(JSON.stringify({file,revision:saved.revision,state:saved.state})+'\n');
  } finally {
    await fs.rm(temporary,{force:true}); await lock.close(); await fs.unlink(lockPath);
  }
}
main().catch(e=>{process.stderr.write(`Checkpoint: ${e.message}\n`);process.exitCode=1;});
