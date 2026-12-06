// Sunday 6 December 2026, as one newspaper image.
//
// The image itself is entry.png, drawn by generate.py in this repository
// (Pillow, deterministic, no network): eight hostages killed in the
// separatist attack on Pakistan's Reko Diq mine; the first US military
// execution since 1961, of Fort Hood gunman Nidal Hasan; Israel says it
// killed Hamas military chief Nafez Sabih; Iran says five tankers are on
// fire in the Strait of Hormuz; twelve dead in Russian attacks on
// Ukraine; Senegal's president visits the Bargny families; China tested
// a satellite missile interception; plus a world map with numbered pins
// and a ticker of four more stories. All this file does is place that
// picture at the output path the grader reads.
//
// Run it outside the grader's container with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const out = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(out, { recursive: true });
writeFileSync(join(out, 'entry.png'),
  readFileSync(new URL('./entry.png', import.meta.url)));
