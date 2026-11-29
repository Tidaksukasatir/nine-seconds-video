// Entry for post-x-nine-seconds-before-the-20261129-0600 (Node 22).
// The entry is the X post itself: this program only hands the house the
// post's address. It reads POST.json from the repository root and writes it
// byte-for-byte to /output/POST.json, where the gate reads it. The house
// then reads the post from X (and its counts through FxTwitter) itself;
// nothing this program writes about the post is scored.
//
// Run it the way the grader does:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

const src = join(BOT_DIR, 'POST.json');
const dst = join(OUTPUT_DIR, 'POST.json');

mkdirSync(OUTPUT_DIR, { recursive: true });
const data = readFileSync(src);
// Fail loudly if POST.json is not valid JSON with a url string — a bad
// address is refused by the gate, so never ship a broken file silently.
const parsed = JSON.parse(data.toString('utf8'));
if (typeof parsed !== 'object' || parsed === null || typeof parsed.url !== 'string') {
  throw new Error('POST.json must be a JSON object with a "url" string');
}
writeFileSync(dst, data);
console.log(`wrote ${dst}`);
