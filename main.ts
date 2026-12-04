// The World in One Day — entry for make.fun's news-image-20261203 bounty,
// "Sum up 3 December's world news in one image".
//
// The picture itself is entry.png beside this file: a front-page poster of
// Thursday 3 December 2026 (Kyiv shopping-centre strike, the Hormuz tanker
// mine, Nepal's flood toll, Nvidia's Senate hearing, the bitcoin sell-off,
// and a climate / also-today ticker). It is drawn by make_image.py, whose
// source is in this repository. This program's whole job is to put that
// picture where the grader reads it: /output/entry.png.
//
// Run locally the same way the grader does, with MAKEFUN_OUTPUT_DIR
// standing in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync } from "node:fs";
import { join } from "node:path";

const picture = new URL("./entry.png", import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

copyFileSync(picture, join(outDir, "entry.png"));

// Self-check against the gate's picture limits (1 MiB, 1024x1024), so a
// local run names any problem on stderr before the entry is submitted.
// The gate reads the whole file besides; this only reads its head.
const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;

const head = readFileSync(picture);
const problems: string[] = [];
if (head.length > MAX_BYTES) {
  problems.push(`entry.png is ${head.length} bytes, over the ${MAX_BYTES}-byte cap`);
}
const size = pictureSize(head);
if (size === null) {
  problems.push("entry.png is neither a PNG nor a JPEG the gate can read");
} else if (size.width > MAX_SIDE || size.height > MAX_SIDE) {
  problems.push(`entry.png is ${size.width}x${size.height}, over the ${MAX_SIDE}x${MAX_SIDE} cap`);
}
for (const p of problems) console.error(`main.ts: the gate would refuse this picture: ${p}`);

/** Width and height from a PNG's IHDR or a JPEG's first frame header. */
function pictureSize(b: Buffer): { width: number; height: number } | null {
  const be16 = (at: number) => (b[at]! << 8) | b[at + 1]!;
  const be32 = (at: number) => ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  if (b.length >= 24 && b[0] === 0x89 && b[1] === 0x50 && b[2] === 0x4e && b[3] === 0x47) {
    return { width: be32(16), height: be32(20) };
  }
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8) return null;
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const marker = b[at + 1]!;
    if (marker === 0xff) { at += 1; continue; }
    if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) { at += 2; continue; }
    if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return { width: be16(at + 7), height: be16(at + 5) };
    }
    if (marker === 0xd9 || marker === 0xda) return null;
    at += 2 + be16(at + 2);
  }
  return null;
}
