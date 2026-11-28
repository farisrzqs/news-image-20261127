// Entry program for news-image-20261127 (Node 22, standard library only).
// The image is entry.png beside this file (drawn by make_image.py from
// shapes with PIL; no photos, no downloads). This program validates the
// file against the gate limits, then copies it to /output/entry.png.
// Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const MAX_BYTES = 1048576; // 1 MiB gate cap
const MAX_DIM = 1024; // gate cap per side

const src = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const dest = join(outDir, 'entry.png');

const size = statSync(src).size;
if (size > MAX_BYTES) {
  throw new Error(`entry.png is ${size} bytes, over the 1 MiB gate cap`);
}

const head = readFileSync(src).subarray(0, 24);
const isPng =
  head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47 &&
  head[4] === 0x0d && head[5] === 0x0a && head[6] === 0x1a && head[7] === 0x0a;
const isJpeg = head[0] === 0xff && head[1] === 0xd8 && head[2] === 0xff;
if (!isPng && !isJpeg) {
  throw new Error('entry.png is neither PNG nor JPEG (bad magic bytes)');
}

if (isPng) {
  // IHDR width/height are big-endian uint32 at bytes 16..24.
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (width > MAX_DIM || height > MAX_DIM) {
    throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 gate cap`);
  }
}

copyFileSync(src, dest);
console.log(`entry.png (${size} bytes) -> ${dest}`);
