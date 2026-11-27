// Entry point: copy the pre-drawn front page into the output directory.
// No network, no subprocesses, no writes anywhere else.
import { copyFileSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
copyFileSync(join(import.meta.dirname, "entry.png"), join(outDir, "entry.png"));
