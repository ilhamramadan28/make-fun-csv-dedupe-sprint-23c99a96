import os

TEXT = """// main.mjs - one read, one indexOf scan, one write; whole lines
// as-is: no split() array, regex, or field parsing.
import { readFileSync, writeFileSync } from 'node:fs';
const text = readFileSync(process.argv[2] ?? '/input/data.in', 'utf8');
const seen = new Set(), kept = []; // header seeds seen: once only
for (let start = 0; start < text.length;) {
  const end = text.indexOf('\\n', start);
  const row = text.slice(start, end < 0 ? undefined : end);
  const size = seen.size;
  seen.add(row); // 1 hash lookup/row: size check, no has()+add()
  if (seen.size > size) kept.push(row); // first occurrence, in order
  if (end < 0) break;
  start = end + 1; // trailing newline: no phantom row, but a
}                  // blank row before it survives once.
writeFileSync(process.argv[3] ?? '/output/data.out',
  kept.length ? kept.join('\\n') + '\\n' : '');
"""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT)
os.chmod(path, 0o644)
