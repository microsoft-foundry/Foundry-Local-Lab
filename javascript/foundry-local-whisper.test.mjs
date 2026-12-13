import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";
import test, { after } from "node:test";
import { fileURLToPath } from "node:url";
import { splitWavIntoChunks } from "./foundry-local-whisper.mjs";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const scratchRoot = process.env.WHISPER_TEST_SCRATCH ?? root;
const dotnet = process.env.WHISPER_TEST_DOTNET;
const harness = process.env.WHISPER_TEST_HARNESS;
const python = process.env.WHISPER_TEST_PYTHON;
fs.mkdirSync(scratchRoot, { recursive: true });
const scratch = fs.mkdtempSync(path.join(scratchRoot, ".whisper-test-"));
after(() => fs.rmSync(scratch, { recursive: true, force: true }));

function chunk(id, data) {
  const header = Buffer.alloc(8);
  header.write(id);
  header.writeUInt32LE(data.length, 4);
  return Buffer.concat([header, data, Buffer.alloc(data.length % 2)]);
}

function wav(pcm, { fmtSize = 16, odd = false, bits = 16, channels = 1, rate = 4 } = {}) {
  const fmt = Buffer.alloc(fmtSize);
  const align = channels * bits / 8;
  fmt.writeUInt16LE(1, 0);
  fmt.writeUInt16LE(channels, 2);
  fmt.writeUInt32LE(rate, 4);
  fmt.writeUInt32LE(rate * align, 8);
  fmt.writeUInt16LE(align, 12);
  fmt.writeUInt16LE(bits, 14);
  const body = Buffer.concat([Buffer.from("WAVE"), chunk("fmt ", fmt),
    ...(odd ? [chunk("JUNK", Buffer.from([1, 2, 3]))] : []), chunk("data", pcm)]);
  const header = Buffer.alloc(8);
  header.write("RIFF");
  header.writeUInt32LE(body.length, 4);
  return Buffer.concat([header, body]);
}

function readChunks(buf) {
  const result = [];
  for (let offset = 12; offset < 8 + buf.readUInt32LE(4);) {
    const size = buf.readUInt32LE(offset + 4);
    result.push({ id: buf.toString("ascii", offset, offset + 4), start: offset + 8, size });
    offset += 8 + size + size % 2;
  }
  return result;
}

function run(track, input) {
  if (track === "JavaScript") return splitWavIntoChunks(input)?.chunkPaths ?? null;
  const command = track === "C#" ? dotnet : python;
  const script = track === "C#" ? harness : path.join(root, "tests", "whisper_chunk_harness.py");
  const child = spawnSync(command, [script, input], {
    encoding: "utf8", env: { ...process.env, TMP: scratch, TEMP: scratch, TMPDIR: scratch, PYTHONDONTWRITEBYTECODE: "1" },
  });
  if (child.status !== 0) throw new Error(child.stderr || child.error?.message);
  return JSON.parse(child.stdout.trim().split(/\r?\n/).at(-1));
}

function check(track, input, expected, alignment, expectedChunks) {
  const paths = run(track, input);
  assert.equal(paths?.length ?? 0, expectedChunks);
  if (!paths) return;
  try {
    const parts = paths.map((p) => {
      const b = fs.readFileSync(p);
      assert.equal(b.readUInt32LE(4) + 8, b.length);
      assert.equal(b.readUInt16LE(32), alignment);
      const data = readChunks(b).find((c) => c.id === "data");
      assert.equal(data.size % alignment, 0);
      return b.subarray(data.start, data.start + data.size);
    });
    assert.deepEqual(Buffer.concat(parts), expected);
  } finally {
    fs.rmSync(path.dirname(paths[0]), { recursive: true, force: true });
  }
}

for (const track of ["JavaScript", "C#", "Python"]) {
  const skip = track === "C#" && (!dotnet || !harness)
    ? "Set WHISPER_TEST_DOTNET and WHISPER_TEST_HARNESS"
    : track === "Python" && !python ? "Set WHISPER_TEST_PYTHON" : false;
  test(`${track}: real sample headers retain exactly the PCM`, { skip }, () => {
    const samples = fs.readdirSync(path.join(root, "samples", "audio")).filter((f) => f.endsWith(".wav"));
    assert.equal(samples.length, 6);
    for (const name of samples) {
      const source = fs.readFileSync(path.join(root, "samples", "audio", name));
      const data = readChunks(source).find((c) => c.id === "data");
      assert.equal(data.start, 46);
      const fmt = readChunks(source).find((c) => c.id === "fmt ");
      const rate = source.readUInt32LE(fmt.start + 4);
      const align = source.readUInt16LE(fmt.start + 12);
      const pcm = source.subarray(data.start, data.start + data.size);
      check(track, path.join(root, "samples", "audio", name), pcm, align,
        pcm.length <= rate * 30 * align ? 0 : Math.ceil(pcm.length / (rate * 30 * align)));
      const size = (rate * 30 + 1) * align;
      const longPcm = Buffer.alloc(size);
      for (let pos = 0; pos < size; pos += pcm.length) pcm.copy(longPcm, pos, 0, Math.min(pcm.length, size - pos));
      const prefix = Buffer.from(source.subarray(0, data.start));
      prefix.writeUInt32LE(size, data.start - 4);
      prefix.writeUInt32LE(data.start + size + size % 2 - 8, 4);
      const input = path.join(scratch, `${track}-sample.wav`);
      fs.writeFileSync(input, Buffer.concat([prefix, longPcm, Buffer.alloc(size % 2)]));
      try { check(track, input, longPcm, align, 2); } finally { fs.rmSync(input); }
    }
  });

  test(`${track}: canonical, padded ancillary and odd PCM chunks`, { skip }, () => {
    for (const opts of [{}, { fmtSize: 18, odd: true, channels: 2 }, { odd: true, bits: 8 }]) {
      const align = (opts.channels ?? 1) * (opts.bits ?? 16) / 8;
      const pcm = Buffer.from(Array.from({ length: 121 * align }, (_, i) => i % 251));
      const input = path.join(scratch, `${track}-fixture.wav`);
      fs.writeFileSync(input, wav(pcm, opts));
      try { check(track, input, pcm, align, 2); } finally { fs.rmSync(input); }
    }
    const input = path.join(scratch, `${track}-short.wav`);
    fs.writeFileSync(input, wav(Buffer.alloc(240)));
    try { check(track, input, Buffer.alloc(240), 2, 0); } finally { fs.rmSync(input); }
  });

  if (track !== "Python") test(`${track}: malformed and unsupported audio is rejected`, { skip }, () => {
    const good = wav(Buffer.alloc(242));
    const badEncoding = Buffer.from(good); badEncoding.writeUInt16LE(3, 20);
    const badAlign = Buffer.from(good); badAlign.writeUInt16LE(1, 32);
    const partialFrame = wav(Buffer.alloc(241));
    const badExtension = wav(Buffer.alloc(242), { fmtSize: 18 }); badExtension.writeUInt16LE(1, 36);
    const odd = wav(Buffer.alloc(242), { odd: true });
    const badChunk = Buffer.from(odd); badChunk.writeUInt32LE(0xffffffff, 40);
    const missingPad = wav(Buffer.alloc(121), { bits: 8 }).subarray(0, 165);
    missingPad.writeUInt32LE(missingPad.length - 8, 4);
    const noData = Buffer.from(good); noData.write("JUNK", 36);
    for (const bytes of [Buffer.alloc(10), good.subarray(0, good.length - 1), badEncoding, badAlign, partialFrame, badExtension, badChunk, missingPad, noData]) {
      const input = path.join(scratch, `${track}-invalid.wav`);
      fs.writeFileSync(input, bytes);
      try { assert.throws(() => run(track, input), /Malformed or unsupported/); }
      finally { fs.rmSync(input); }
    }
  });
}

test("JavaScript: partial chunk writes are removed on failure", () => {
  const input = path.join(scratch, "write-failure.wav");
  fs.writeFileSync(input, wav(Buffer.alloc(242)));
  const original = fs.writeFileSync;
  const originalMkdtemp = fs.mkdtempSync;
  let created;
  fs.mkdtempSync = (...args) => {
    created = originalMkdtemp(...args);
    return created;
  };
  let writes = 0;
  fs.writeFileSync = (...args) => {
    if (++writes === 2) throw new Error("Simulated write failure");
    return original(...args);
  };
  try {
    assert.throws(() => splitWavIntoChunks(input), /Simulated write failure/);
    assert.ok(created);
    assert.equal(fs.existsSync(created), false);
  } finally {
    fs.writeFileSync = original;
    fs.mkdtempSync = originalMkdtemp;
    fs.rmSync(input);
  }
});
