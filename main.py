CODE = """// main.mjs — CSV dedupe: header once, exact duplicate rows removed,
// first occurrence kept, original order preserved. One Set, one pass.
import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';

const file = readdirSync('/input').find((n) => n.endsWith('.in'));
const text = readFileSync(`/input/${file}`, 'utf8');
const lines = text.split('\\n');
if (lines.length && lines[lines.length - 1] === '') lines.pop();

const seen = new Set(); // exact whole-line keys, O(1) per row
const out = [];
for (let i = 0; i < lines.length; i++) {
  const row = lines[i];
  if (i === 0) { out.push(row); continue; }   // header, unchanged, once
  if (seen.has(row)) continue;               // exact duplicate: drop
  seen.add(row);
  out.push(row);
}
mkdirSync('/output', { recursive: true });
writeFileSync(`/output/${file.slice(0, -3)}.out`, out.join('\\n') + '\\n');
"""


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CODE)


if __name__ == "__main__":
    main()
