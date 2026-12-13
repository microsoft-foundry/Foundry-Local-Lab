/**
 * Whisper Voice Transcription with Foundry Local
 * Transcribes WAV audio files using the OpenAI Whisper model running locally.
 *
 * Uses the Foundry Local SDK's native AudioSession for transcription,
 * which handles all ONNX inference and audio preprocessing internally.
 *
 * Requires: foundry-local-sdk
 * Usage: node foundry-local-whisper.mjs [path-to-wav-file]
 */

import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { fileURLToPath, pathToFileURL } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const modelAlias = "whisper-medium";

async function transcribe(session, audioPath, Item, Request) {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find((item) => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  return result.text;
}

// ---- Helper: split a WAV file into ≤30-second chunk files ----------------
// Whisper's encoder processes exactly 30 seconds per pass. For longer files
// we split the PCM data, write temporary WAV files, and transcribe each.
// See https://github.com/microsoft/Foundry-Local/issues/517

const CHUNK_SECONDS = 30;

export function splitWavIntoChunks(wavPath) {
  const buf = fs.readFileSync(wavPath);
  const invalid = () => { throw new Error("Malformed or unsupported PCM WAV file."); };
  if (buf.length < 12 || buf.toString("ascii", 0, 4) !== "RIFF" ||
      buf.toString("ascii", 8, 12) !== "WAVE") invalid();
  const riffEnd = 8 + buf.readUInt32LE(4);
  if (riffEnd < 12 || riffEnd > buf.length) invalid();
  let format, pcmData;
  for (let offset = 12; offset < riffEnd;) {
    if (riffEnd - offset < 8) invalid();
    const id = buf.toString("ascii", offset, offset + 4);
    const size = buf.readUInt32LE(offset + 4);
    const start = offset + 8;
    const end = start + size;
    const next = end + (size % 2);
    if (next > riffEnd) invalid();
    if (id === "fmt ") {
      if (format || size < 16 || size === 17 ||
          (size >= 18 && buf.readUInt16LE(start + 16) > size - 18)) invalid();
      format = {
        encoding: buf.readUInt16LE(start),
        channels: buf.readUInt16LE(start + 2),
        rate: buf.readUInt32LE(start + 4),
        byteRate: buf.readUInt32LE(start + 8),
        alignment: buf.readUInt16LE(start + 12),
        bits: buf.readUInt16LE(start + 14),
      };
    } else if (id === "data") {
      if (pcmData) invalid();
      pcmData = buf.subarray(start, end);
    }
    offset = next;
  }
  if (!format || !pcmData || !pcmData.length) invalid();
  const { channels: numChannels, rate: sampleRate, bits: bitsPerSample } = format;
  const bytesPerSample = (bitsPerSample / 8) * numChannels;
  if (format.encoding !== 1 || !numChannels || !sampleRate ||
      ![8, 16, 24, 32].includes(bitsPerSample) ||
      format.alignment !== bytesPerSample ||
      format.byteRate !== sampleRate * bytesPerSample ||
      pcmData.length % bytesPerSample !== 0) invalid();
  const totalSamples = pcmData.length / bytesPerSample;
  const chunkSamples = CHUNK_SECONDS * sampleRate;

  if (totalSamples <= chunkSamples) return null; // no splitting needed

  const numChunks = Math.ceil(totalSamples / chunkSamples);
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), "whisper-chunks-"));
  const chunkPaths = [];

  try {
    for (let i = 0; i < numChunks; i++) {
      const startByte = i * chunkSamples * bytesPerSample;
      const endByte = Math.min(startByte + chunkSamples * bytesPerSample, pcmData.length);
      const chunkPcm = pcmData.subarray(startByte, endByte);
      const chunkLen = chunkPcm.length;

      // Build a new WAV header for this chunk
      const header = Buffer.alloc(44);
      header.write("RIFF", 0);
      header.writeUInt32LE(36 + chunkLen + (chunkLen % 2), 4);
      header.write("WAVE", 8);
      header.write("fmt ", 12);
      header.writeUInt32LE(16, 16); // fmt chunk size
      header.writeUInt16LE(1, 20);  // PCM format
      header.writeUInt16LE(numChannels, 22);
      header.writeUInt32LE(sampleRate, 24);
      header.writeUInt32LE(sampleRate * bytesPerSample, 28);
      header.writeUInt16LE(bytesPerSample, 32);
      header.writeUInt16LE(bitsPerSample, 34);
      header.write("data", 36);
      header.writeUInt32LE(chunkLen, 40);

      const chunkPath = path.join(tmpDir, `chunk-${i}.wav`);
      fs.writeFileSync(chunkPath, Buffer.concat([header, chunkPcm, Buffer.alloc(chunkLen % 2)]));
      chunkPaths.push(chunkPath);
    }
  } catch (error) {
    fs.rmSync(tmpDir, { recursive: true, force: true });
    throw error;
  }

  return { chunkPaths, tmpDir, numChunks, duration: totalSamples / sampleRate };
}

async function main() {
  const { AudioSession, FoundryLocalManager, Item, Request } = await import("foundry-local-sdk");
  const samplesDir = path.join(__dirname, "..", "samples", "audio");
  let audioFiles;
  if (process.argv[2]) {
    const filePath = process.argv[2];
    if (!fs.existsSync(filePath)) throw new Error(`Audio file not found: ${filePath}`);
    audioFiles = [filePath];
  } else {
    if (!fs.existsSync(samplesDir)) throw new Error(`Samples directory not found: ${samplesDir}`);
    audioFiles = fs.readdirSync(samplesDir)
      .filter((f) => f.startsWith("zava-") && f.endsWith(".wav"))
      .sort().map((f) => path.join(samplesDir, f));
    if (!audioFiles.length) throw new Error(`No WAV files found in ${samplesDir}`);
  }

  // ---- Step 1: Prepare the model -------------------------------------------

  console.log(`Initialising Foundry Local with model: ${modelAlias}...`);
  const manager = FoundryLocalManager.create({ appName: "FoundryLocalWorkshop" });
  let model;
  let session;
  let loaded = false;
  try {
    model = await manager.catalog.getModel(modelAlias);

    if (!model.isCached) {
      console.log(`Downloading model: ${modelAlias} (this may take several minutes)...`);
      await model.download();
      console.log(`Download complete: ${modelAlias}`);
    }

    await model.load();
    loaded = true;
    console.log(`Model ready: ${model.id}`);

    // ---- Step 2: Create an AudioSession for transcription ------------------

    session = new AudioSession(model);
    console.log("Audio session ready.\n");

    // ---- Step 3: Transcribe each audio file --------------------------------

    for (const audioPath of audioFiles) {
      const filename = path.basename(audioPath);
      console.log("=".repeat(60));
      console.log(`File: ${filename}`);
      console.log("=".repeat(60));

      const t0 = Date.now();
      const chunks = splitWavIntoChunks(audioPath);

      let text;
      if (!chunks) {
        // Short audio (≤30 s) — single pass
        text = await transcribe(session, audioPath, Item, Request);
      } else {
        // Long audio — transcribe each chunk and concatenate
        console.log(`  Audio is ${chunks.duration.toFixed(1)}s — splitting into ${chunks.numChunks} chunks of ${CHUNK_SECONDS}s`);
        try {
          const parts = [];
          for (let i = 0; i < chunks.chunkPaths.length; i++) {
            const chunkDur = Math.min(CHUNK_SECONDS, chunks.duration - i * CHUNK_SECONDS);
            process.stdout.write(`  Chunk ${i + 1}/${chunks.numChunks} (${chunkDur.toFixed(1)}s)... `);
            const result = await transcribe(session, chunks.chunkPaths[i], Item, Request);
            console.log("done");
            if (result) parts.push(result);
          }
          text = parts.join(" ");
        } finally {
          fs.rmSync(chunks.tmpDir, { recursive: true, force: true });
        }
      }
      const elapsed = ((Date.now() - t0) / 1000).toFixed(1);
      console.log(text);
      console.log(`(${elapsed}s)\n`);
    }

    console.log(`Done — transcribed ${audioFiles.length} file(s).`);
  } finally {
    try {
      session?.dispose();
    } finally {
      try {
        if (loaded) await model.unload();
      } finally {
        manager.dispose();
      }
    }
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  await main();
}
