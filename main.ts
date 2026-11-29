// Hand-in for the 28 November 2026 one-day news image.
// The poster is committed as entry.png; this program only verifies it and copies it to /output.
// No clock, no randomness and no network: two runs write identical bytes.

import { copyFileSync, fstatSync, openSync, readSync, closeSync } from 'node:fs';
import { join } from 'node:path';

const source = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

const problems = inspectPng(source);
if (problems.length > 0) {
  for (const line of problems) console.error(`main.ts: ${line}`);
  process.exitCode = 1;
} else {
  copyFileSync(source, target);
}

// The gate reads exactly the bytes copied, so the checks below mirror its published picture limits.
function inspectPng(file: URL): string[] {
  const fd = openSync(file, 'r');
  let bytes: number;
  let head: Buffer;
  try {
    bytes = fstatSync(fd).size;
    head = Buffer.alloc(Math.min(bytes, 64));
    head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
  } finally {
    closeSync(fd);
  }
  const signature = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (head.length < 24 || !signature.every((v, i) => head[i] === v) || head.toString('ascii', 12, 16) !== 'IHDR') {
    return ['entry.png is not a whole PNG'];
  }
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (width < 1 || height < 1) return ['entry.png has an empty IHDR size'];
  if (width > 1024 || height > 1024) return [`entry.png is ${width}x${height}, past the 1024 pixel cap`];
  if (bytes > 1048576) return [`entry.png is ${bytes} bytes, past the 1 MiB cap`];
  return [];
}
