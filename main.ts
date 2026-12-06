// One newspaper page for Sunday 6 December 2026.
//
// entry.png, drawn in this repository by generate.py (Pillow, no network,
// no clock, deterministic), sums up the day: eight hostages killed when
// separatists attacked the Reko Diq mine in Pakistan; the first US
// military execution since 1961, of Fort Hood gunman Nidal Hasan; Israel
// saying it killed Hamas military chief Nafez Sabih; Iran saying five
// tankers are burning in the Strait of Hormuz; twelve dead in Russian
// attacks on Ukraine; Senegal's president with the Bargny families;
// Reuters reporting a Chinese satellite missile-intercept test; plus a
// schematic map with numbered pins and a four-story ticker. This file
// only carries that picture to the output path the grader reads.
//
// Local run:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const entry = readFileSync(new URL("./entry.png", import.meta.url));

mkdirSync(outputDir, { recursive: true });
writeFileSync(join(outputDir, "entry.png"), entry);
