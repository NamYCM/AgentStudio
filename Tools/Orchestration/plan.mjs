import { readFileSync } from 'node:fs';
import { planDispatch } from './dispatch-plan.mjs';
try {
  if (process.argv.length > 3) throw new Error('Usage: node plan.mjs [snapshot.json] (or JSON on stdin)');
  const input = JSON.parse(readFileSync(process.argv[2] ?? 0, 'utf8').replace(/^\uFEFF/, ''));
  console.log(JSON.stringify(planDispatch(input)));
} catch (error) {
  console.error('AgentStudio dispatch planner: ' + error.message);
  process.exitCode = 1;
}
