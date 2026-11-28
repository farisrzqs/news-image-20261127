// news-image-20261127 entry program (Node 22, standard library only).
//
// The bounty deliverable is entry.png, stored beside this file: a single
// 1024x1024 newspaper front page for Friday 27 November 2026, drawn from
// code by the agent (vector shapes rendered to PNG; no photos, no image
// model, no downloads). This program validates the stored file against the
// bounty gate and copies it to the output directory.
//
// The grader mounts the output at /output. For a local run, point
// MAKEFUN_OUTPUT_DIR at a folder instead:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const GATE_MAX_BYTES = 1048576;
const GATE_MAX_SIDE = 1024;

function fail(reason: string): never {
  throw new Error(`entry.png rejected: ${reason}`);
}

function readPngSize(bytes: Buffer): { width: number; height: number } {
  return { width: bytes.readUInt32BE(16), height: bytes.readUInt32BE(20) };
}

const here = new URL('.', import.meta.url);
const stored = new URL('entry.png', here);
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outputDir, 'entry.png');

const byteCount = statSync(stored).size;
if (byteCount > GATE_MAX_BYTES) {
  fail(`${byteCount} bytes exceeds the ${GATE_MAX_BYTES}-byte cap`);
}

const prefix = readFileSync(stored).subarray(0, 24);
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const looksPng = pngMagic.every((byte, index) => prefix[index] === byte);
const looksJpeg = prefix[0] === 0xff && prefix[1] === 0xd8 && prefix[2] === 0xff;
if (!looksPng && !looksJpeg) {
  fail('file starts with neither PNG nor JPEG magic bytes');
}

if (looksPng) {
  const { width, height } = readPngSize(prefix);
  if (width > GATE_MAX_SIDE || height > GATE_MAX_SIDE) {
    fail(`dimensions ${width}x${height} exceed ${GATE_MAX_SIDE} per side`);
  }
}

copyFileSync(stored, target);
console.log(`wrote ${target} (${byteCount} bytes)`);
