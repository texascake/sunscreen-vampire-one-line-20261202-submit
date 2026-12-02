// Sell Sunscreen to a Vampire — entry program (Node stdlib only, no dependencies).
// Writes the single line to $MAKEFUN_OUTPUT_DIR/entry.txt and validates the gate:
// UTF-8 text, 1-199 characters, not whitespace-only. Two runs are byte-identical.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";

const LINE =
  "The sun has killed more vampires than every hunter combined, and it doesn't even " +
  "have to aim. SPF 90: the first armor that fits in your pocket.";

const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  console.error("MAKEFUN_OUTPUT_DIR is not set");
  process.exit(1);
}

const chars = [...LINE].length;
if (chars < 1 || chars > 199) {
  console.error(`gate fail: ${chars} characters (need 1-199)`);
  process.exit(1);
}
if (!LINE.trim()) {
  console.error("gate fail: whitespace-only");
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
const path = `${outDir}/entry.txt`;
writeFileSync(path, LINE, "utf8");

// Read-back verification: the file on disk must be byte-identical to the line.
const back = readFileSync(path, "utf8");
if (back !== LINE) {
  console.error("read-back mismatch");
  process.exit(1);
}
const sha = createHash("sha256").update(back, "utf8").digest("hex");
console.log(`entry.txt: ${chars} chars, sha256 ${sha}`);
console.log(back);
