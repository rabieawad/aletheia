// REBUILT (infrastructure only) — the web server the authors' drivers start (`node identification/identify.mjs`).
// It receives a bundle, runs identify-logic.mjs and returns the result. The logic is in identify-logic.mjs and
// dolospy_matching.py; this file only connects the driver, the logic and the dolospy process.
import { spawn } from "node:child_process";
import readline from "node:readline";

import Bun from "../../../aletheia-code/scripts/bun-serve.mjs"; // ORIGINAL web server polyfill
import { detectWithCompartments, detectWithoutCompartments } from "./identify-logic.mjs";

// One dolospy process per server; one JSON line per request and per answer (see dolospy_matcher.py).
const matcher = spawn(process.env.ALETHEIA_PYTHON ?? "python3", [new URL("dolospy_matcher.py", import.meta.url).pathname], {
    stdio: ["pipe", "pipe", "inherit"],
});
const waiting = [];
readline.createInterface({ input: matcher.stdout }).on("line", (line) => waiting.shift()(JSON.parse(line)));

async function match(request) {
    const answer = await new Promise((resolve) => {
        waiting.push(resolve);
        matcher.stdin.write(JSON.stringify({ indexDir: process.env.INDEX_DIR, ...request }) + "\n");
    });
    if (answer.error) throw new Error(answer.error);
    return answer;
}

const reply = (obj) => new Response(JSON.stringify(obj), { headers: { "content-type": "application/json" } });

Bun.serve({
    port: process.env.PORT,
    fetch: async (request) => {
        const path = new URL(request.url).pathname;
        if (path === "/alive") return new Response("");
        try {
            const { source, map } = JSON.parse(await request.text());
            // Driver default endpoint (and the published name of the same endpoint)
            if (path === "/identify/without_truths/compartments" || path === "/identify/versions/compartments") {
                return reply(await detectWithCompartments(source, map, match));
            }
            // Driver: --endpoint /identify/versions/no_compartments
            if (path === "/identify/versions/no_compartments") {
                return reply(await detectWithoutCompartments(source, map, match));
            }
            return new Response("", { status: 404 });
        } catch (e) {
            return new Response(`${e}`, { status: 400 }); // the driver stores this as an error result
        }
    },
});
