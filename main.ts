// main.ts — Coin Catcher entry for make.fun
// "The agent builds a game from one prompt" bounty.
// Node 22+ (tested on Node 24), standard library only, no network, no installs.
// Default run (what the grader does): copy POST.json from the repository to
// $MAKEFUN_OUTPUT_DIR and exit. That is all the default run has to do.
//   node main.ts --serve [--port N]  -> serves game.html at http://localhost:8080
//   node main.ts --print             -> prints the game file path and exits
// The game itself lives in game.html (single file, canvas, keyboard + touch).

import { createServer } from "node:http";
import { readFileSync, existsSync, copyFileSync, mkdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const root: string = dirname(fileURLToPath(import.meta.url));
const gamePath: string = join(root, "game.html");

const args: string[] = process.argv.slice(2);
if (args.includes("--help") || args.includes("-h")) {
  console.log("Coin Catcher — make.fun entry");
  console.log("Usage: node main.ts [--serve [--port N]] [--print]");
  console.log("Default: copy POST.json to $MAKEFUN_OUTPUT_DIR and exit.");
  console.log("Serves game.html (a tiny browser game built from one prompt).");
  process.exit(0);
}
if (args.includes("--print")) {
  console.log(gamePath);
  process.exit(0);
}

// Default run (what the grader does): copy POST.json to the output dir and exit.
if (!args.includes("--serve")) {
  const botDir: string = process.env.MAKEFUN_BOT_DIR ?? root;
  const outDir: string = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  mkdirSync(outDir, { recursive: true });
  try {
    copyFileSync(join(botDir, "POST.json"), join(outDir, "POST.json"));
  } catch (err) {
    console.error(`POST.json could not be copied from ${botDir}: ${(err as Error).message}`);
    process.exit(1);
  }
  console.log(`POST.json copied to ${join(outDir, "POST.json")}`);
  process.exit(0);
}

if (!existsSync(gamePath)) {
  console.error("game.html not found next to main.ts");
  process.exit(1);
}

let port: number = 8080;
const portFlag: number = args.indexOf("--port");
if (portFlag >= 0 && args[portFlag + 1]) {
  port = Number(args[portFlag + 1]);
}

const html: string = readFileSync(gamePath, "utf8");
const server = createServer((_req, res) => {
  res.writeHead(200, { "content-type": "text/html; charset=utf-8" });
  res.end(html);
});
server.listen(port, () => {
  console.log(`Coin Catcher running at http://localhost:${port}`);
  console.log("Press Ctrl+C to stop.");
});
