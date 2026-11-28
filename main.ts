// Entry point for the news-image-20261127 submission.
//
// The picture itself lives in this repository as entry.png, drawn ahead
// of time by build_image.py. All this program has to do is place those
// exact bytes at the output location the grader expects, so the result
// is identical on every run and needs no network access at all.

import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

console.log(`wrote ${target} from ${source}`);
