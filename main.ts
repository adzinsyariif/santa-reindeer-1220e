// Santa's Reindeer Caught Napping on the Job — make.fun entry.
// Copies the finished picture shipped in this repo to the output folder.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png"); // script-relative, never cwd-relative
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });
const dest = join(outDir, "entry.png");
copyFileSync(source, dest);
console.log(`entry.png (1024x1024) written to ${dest}`);
