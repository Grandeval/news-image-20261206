// news-image-20261206 entry (Node 22, standard library only).
// The entry image is the entry.png next to this file, drawn for Sunday
// 6 December 2026 by draw.py in this repository. This program just copies
// it to the grader's output directory, so both graded runs write the same
// bytes. Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join } from 'node:path';

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const PICTURE = new URL('./entry.png', import.meta.url);

if (!existsSync(OUT_DIR)) mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(PICTURE, join(OUT_DIR, 'entry.png'));

// Read the copy back and confirm it is byte-for-byte the picture beside
// this file, so a partial or stale write is caught here, not by the gate.
const copied = readFileSync(join(OUT_DIR, 'entry.png'));
const source = readFileSync(PICTURE);
if (!copied.equals(source)) {
  console.error('main.ts: copied entry.png does not match the source file');
  process.exit(1);
}
const sha = createHash('sha256').update(copied).digest('hex');

// Local pre-flight: warn on stderr when the picture breaks the gate's
// limits (at most 1 MiB, at most 1024 by 1024 pixels). The gate itself
// still decides; this only surfaces a problem before submitting.
const bytes = readFileSync(PICTURE);
const problems: string[] = [];
if (bytes.length > 1048576) problems.push(`entry.png is ${bytes.length} bytes (max 1048576)`);
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!pngMagic.every((v, i) => bytes[i] === v)) problems.push('entry.png is not a PNG');
else {
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width > 1024 || height > 1024) problems.push(`entry.png is ${width}x${height} (max 1024x1024)`);
}
for (const line of problems) console.error(`main.ts: ${line}`);
console.error(`main.ts: copied entry.png (${statSync(PICTURE).size} bytes, sha256 ${sha}) to ${OUT_DIR}/entry.png`);
