// news-image-20261128 entry (Node 22, standard library only).
// The image beside this file is the entry: a newspaper front page summing up
// Saturday 28 November 2026, drawn by build-image.py. This program copies it
// to /output/entry.png and refuses, on stderr, when it is past the gate's
// limits (at most 1 MiB, at most 1024 by 1024 pixels, a whole PNG or JPEG).
//
// Local check: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, fstatSync, openSync, readSync, closeSync } from 'node:fs';
import { join } from 'node:path';

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const SRC = new URL('./entry.png', import.meta.url);
const DEST = join(OUT_DIR, 'entry.png');

copyFileSync(SRC, DEST);

const problems = gateProblems(SRC, { maxBytes: 1048576, maxWidth: 1024, maxHeight: 1024 });
for (const line of problems) console.error(line);

function gateProblems(file: URL, limits: { maxBytes: number; maxWidth: number; maxHeight: number }): string[] {
  const fd = openSync(file, 'r');
  let size: number;
  let head: Buffer;
  try {
    size = fstatSync(fd).size;
    head = Buffer.alloc(Math.min(size, 4 * 1024 * 1024));
    head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
  } finally {
    closeSync(fd);
  }
  const found: string[] = [];
  if (size > limits.maxBytes) found.push(`gate: entry.png is ${size} bytes (max ${limits.maxBytes})`);
  const dims = pngDims(head) ?? jpegDims(head);
  if (dims === null) found.push('gate: entry.png is neither a PNG nor a JPEG');
  else if (dims.width > limits.maxWidth || dims.height > limits.maxHeight) {
    found.push(`gate: entry.png is ${dims.width}x${dims.height} pixels (max ${limits.maxWidth}x${limits.maxHeight})`);
  }
  return found;
}

function pngDims(b: Buffer): { width: number; height: number } | null {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length < 24 || !sig.every((v, i) => b[i] === v)) return null;
  if (b.toString('ascii', 12, 16) !== 'IHDR') return null;
  return { width: b.readUInt32BE(16), height: b.readUInt32BE(20) };
}

function jpegDims(b: Buffer): { width: number; height: number } | null {
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const marker = b[at + 1]!;
    if (marker === 0xff) at += 1;
    else if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) at += 2;
    else if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return { width: (b[at + 7]! << 8) | b[at + 8]!, height: (b[at + 5]! << 8) | b[at + 6]! };
    } else if (marker === 0xd9 || marker === 0xda) return null;
    else at += 2 + ((b[at + 2]! << 8) | b[at + 3]!);
  }
  return null;
}
