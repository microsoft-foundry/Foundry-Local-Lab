import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import test from "node:test";

const source = await readFile(new URL("../src/javascript/editor.mjs", import.meta.url), "utf8");
const stubbed = source.replace(
  'import { client, modelId } from "./foundryConfig.mjs";',
  'const modelId = "test"; const client = globalThis.editorTestClient;'
);
globalThis.editorTestClient = {
  chat: { completions: { create: async () => ({ choices: [{ message: { content: globalThis.editorTestContent } }] }) } },
};
const { edit } = await import(`data:text/javascript;base64,${Buffer.from(stubbed).toString("base64")}`);

test("editor accepts only valid decisions", async () => {
  for (const content of ['{"decision":"accept"}', '```json\n{"decision":"REVISE"}\n```']) {
    globalThis.editorTestContent = content;
    assert.ok(["accept", "revise"].includes((await edit("article", "feedback")).decision.toLowerCase()));
  }
  for (const content of [null, "", "not json", "null", "[]", "{}", '{"decision":null}',
    '{"decision":1}', '{"decision":"unknown"}', '{"decision":"revise later"}']) {
    globalThis.editorTestContent = content;
    await assert.rejects(edit("article", "feedback"), /Invalid editor response/);
  }
});

test("web stream emits an error for an invalid initial or revision decision", async () => {
  const server = await readFile(new URL("../src/javascript/server.mjs", import.meta.url), "utf8");
  const sendLine = server.slice(server.indexOf("function sendLine("), server.indexOf("/** Serve a static file"));
  const handler = server.slice(server.indexOf("async function handleArticle("), server.indexOf("// Create HTTP server"));
  const handleArticle = new Function("research", "findProducts", "write", "processWriterOutput", "edit",
    `${sendLine}\n${handler}\nreturn handleArticle;`)(
    async () => ({}), async () => [], async function* () { yield "article"; },
    () => ({ article: "article", feedback: "" }), edit
  );

  for (const contents of [["bad json"], ['{"decision":"revise"}', "{}"]]) {
    let index = 0;
    globalThis.editorTestClient.chat.completions.create = async () => ({
      choices: [{ message: { content: contents[index++] } }],
    });
    const lines = [];
    const req = { async *[Symbol.asyncIterator]() { yield "{}"; } };
    const res = { writeHead() {}, write(line) { lines.push(JSON.parse(line)); }, end() {} };
    await handleArticle(req, res);
    assert.equal(lines.at(-1).type, "error");
    assert.match(lines.at(-1).message, /Invalid editor response/);
    assert.equal(lines.filter((line) => line.type === "editor").length, contents.length - 1);
    if (contents.length === 2) {
      const lastEditorStart = lines.findLastIndex((line) =>
        line.type === "message" && line.message === "Starting editor agent task..."
      );
      const revision = lines.findIndex((line) => line.message.startsWith("Revision 1:"));
      assert.ok(revision > -1 && lastEditorStart > revision);
      assert.equal(lastEditorStart, lines.length - 2);
      assert.equal(lines[revision + 1].message, "Starting researcher agent task...");
    }
  }
});
