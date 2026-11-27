import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

// The render is prepared by tools/render.ps1. The contest runner only needs
// Node's standard library and produces the identical PNG on every run.
const image = readFileSync(new URL('./entry.png', import.meta.url));
const signature = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
if (!image.subarray(0, 8).equals(signature) || image.length < 45) {
  throw new Error('Expected a complete PNG');
}

const width = image.readUInt32BE(16);
const height = image.readUInt32BE(20);
if (width !== 1024 || height !== 1024 || image.length > 1024 * 1024) {
  throw new Error(`Invalid entry dimensions or size: ${width}×${height}, ${image.length} bytes`);
}
const endChunk = Buffer.from([0, 0, 0, 0, 73, 69, 78, 68, 174, 66, 96, 130]);
if (!image.subarray(-endChunk.length).equals(endChunk)) {
  throw new Error('PNG lacks its final chunk');
}

const output = process.env.MAKEFUN_OUTPUT_DIR || '/output';
mkdirSync(output, { recursive: true });
writeFileSync(join(output, 'entry.png'), image);
