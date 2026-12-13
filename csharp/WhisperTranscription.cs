using Microsoft.AI.Foundry.Local;
using Microsoft.Extensions.Logging.Abstractions;
using System.Buffers.Binary;

namespace Examples;

/// <summary>
/// Part 9: Whisper voice transcription with Foundry Local.
/// Transcribes WAV audio files using the OpenAI Whisper model running locally.
/// Uses the Foundry Local SDK's built-in audio client.
/// </summary>
public static class WhisperTranscription
{
    public static async Task RunAsync(string[] args)
    {
        var alias = "whisper-medium";
        var samplesDir = FindSamplesDirectory();

        // Determine which files to transcribe
        string[] audioFiles;
        if (args.Length > 1)
        {
            // A specific file was passed after the "whisper" command
            var filePath = args[1];
            if (!File.Exists(filePath))
            {
                Console.WriteLine($"Audio file not found: {filePath}");
                Console.WriteLine("Usage: dotnet run whisper <path-to-wav-file>");
                return;
            }
            audioFiles = [filePath];
        }
        else
        {
            // Default: transcribe all Zava sample WAV files
            if (!Directory.Exists(samplesDir))
            {
                Console.WriteLine($"Samples directory not found: {samplesDir}");
                Console.WriteLine("Run 'python samples/audio/generate_samples.py' first.");
                return;
            }
            audioFiles = Directory.GetFiles(samplesDir, "zava-*.wav")
                .OrderBy(f => f).ToArray();

            if (audioFiles.Length == 0)
            {
                Console.WriteLine($"No WAV files found in {samplesDir}");
                Console.WriteLine("Run 'python samples/audio/generate_samples.py' first.");
                return;
            }
        }

        // Step 1: Start the Foundry Local service
        Console.WriteLine("Starting Foundry Local service...");
        await FoundryLocalManager.CreateAsync(
            new Configuration
            {
                AppName = "FoundryLocalSamples",
                Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
            }, NullLogger.Instance, default);
        var manager = FoundryLocalManager.Instance;
        var executionProviders = manager.DiscoverEps();
        if (executionProviders.Length > 0 && executionProviders.Any(ep => !ep.IsRegistered))
        {
            Console.WriteLine("Preparing execution providers...");
            var epResult = await manager.DownloadAndRegisterEpsAsync(
                (epName, percent) => Console.Write($"\rSetting up {epName}: {percent:F1}%"));
            Console.WriteLine();
            if (!epResult.Success)
                Console.WriteLine(
                    $"Execution provider setup did not complete: {epResult.Status}. " +
                    $"Failed providers: {string.Join(", ", epResult.FailedEps)}. Continuing to model selection; inference needs a compatible registered provider.");
        }
        await manager.StartWebServiceAsync(default);

        // Step 2: Get the model from the catalog
        var catalog = await manager.GetCatalogAsync(default);
        var model = await catalog.GetModelAsync(alias, default);

        // Step 3: Check if the model is already downloaded
        var isCached = await model.IsCachedAsync(default);

        if (isCached)
        {
            Console.WriteLine($"Model already downloaded: {alias}");
        }
        else
        {
            Console.WriteLine($"Downloading model: {alias} (this may take several minutes)...");
            await model.DownloadAsync(null, default);
            Console.WriteLine($"Download complete: {alias}");
        }

        // Step 4: Load the model into memory
        Console.WriteLine($"Loading model: {alias}...");
        await model.LoadAsync(default);
        Console.WriteLine($"Loaded model: {model.Id}\n");

        // Step 5: Create a native audio session for transcription
        using (var audioSession = new AudioSession(model))
        {
            audioSession.SetOptions(new RequestOptions
            {
                AdditionalOptions = new Dictionary<string, string> { ["language"] = "en" }
            });
            audioSession.SetStreaming(true);

            // Step 6: Transcribe each audio file
            foreach (var audioPath in audioFiles)
            {
                var filename = Path.GetFileName(audioPath);
                Console.WriteLine(new string('=', 60));
                Console.WriteLine($"File: {filename}");
                Console.WriteLine(new string('=', 60));

                // Split long audio into 30-second chunks to work around Whisper's
                // 30-second encoder window. See https://github.com/microsoft/Foundry-Local/issues/517
                var chunkPaths = SplitWavIntoChunks(audioPath);

                if (chunkPaths == null)
                {
                    Console.WriteLine(await TranscribeAudioAsync(audioSession, audioPath));
                }
                else
                {
                    // Long audio — transcribe each chunk and concatenate
                    try
                    {
                        var parts = new List<string>();
                        for (var i = 0; i < chunkPaths.Count; i++)
                        {
                            Console.Write($"  Chunk {i + 1}/{chunkPaths.Count}... ");
                            var transcript = await TranscribeAudioAsync(audioSession, chunkPaths[i]);
                            Console.WriteLine("done");
                            if (!string.IsNullOrWhiteSpace(transcript))
                                parts.Add(transcript);
                        }
                        Console.WriteLine(string.Join(" ", parts));
                    }
                    finally
                    {
                        Directory.Delete(Path.GetDirectoryName(chunkPaths[0])!, recursive: true);
                    }
                }
                Console.WriteLine();
            }
        }

        Console.WriteLine($"Done — transcribed {audioFiles.Length} file(s).");

        // Cleanup: unload the model to release resources
        await model.UnloadAsync(default);
    }

    private static async Task<string> TranscribeAudioAsync(AudioSession audioSession, string audioPath)
    {
        using var request = new Request();
        request.AddItem(new AudioItem(audioPath));
        await using var response = audioSession.ProcessStreamingRequestAsync(request);
        var transcript = new System.Text.StringBuilder();

        await foreach (var item in response)
        {
            using (item)
            {
                if (item is SpeechSegmentItem segment)
                    transcript.Append(segment.Text);
            }
        }

        using var finalResponse = await response.FinalResponse;
        return transcript.ToString();
    }

    /// <summary>
    /// Walk up from both AppContext.BaseDirectory and the current directory
    /// to locate the samples/audio folder, handling varying build output depths.
    /// </summary>
    private static string FindSamplesDirectory()
    {
        var candidates = new[] { AppContext.BaseDirectory, Directory.GetCurrentDirectory() };
        foreach (var start in candidates)
        {
            var dir = start;
            for (var i = 0; i < 8; i++)
            {
                var samplesPath = Path.Combine(dir, "samples", "audio");
                if (Directory.Exists(samplesPath))
                    return samplesPath;

                var parent = Directory.GetParent(dir);
                if (parent == null) break;
                dir = parent.FullName;
            }
        }
        return Path.Combine(AppContext.BaseDirectory, "..", "..", "..", "..", "..", "samples", "audio");
    }

    /// <summary>
    /// Split a WAV file into ≤30-second chunk files. Returns null if the file
    /// is already 30 seconds or shorter. Temporary files are written to a
    /// unique temp directory and the caller is responsible for cleanup.
    /// </summary>
    private static List<string>? SplitWavIntoChunks(string wavPath)
    {
        const int chunkSeconds = 30;
        const int headerSize = 44;

        var fileBytes = File.ReadAllBytes(wavPath);
        var bytes = fileBytes.AsSpan();
        static InvalidDataException Invalid() => new("Malformed or unsupported PCM WAV file.");
        if (bytes.Length < 12 || !bytes[..4].SequenceEqual("RIFF"u8) ||
            !bytes.Slice(8, 4).SequenceEqual("WAVE"u8)) throw Invalid();
        var riffEnd = 8L + BinaryPrimitives.ReadUInt32LittleEndian(bytes.Slice(4, 4));
        if (riffEnd < 12 || riffEnd > bytes.Length) throw Invalid();
        var formatFound = false;
        var dataFound = false;
        ushort encoding = 0, numChannels = 0, bitsPerSample = 0, blockAlign = 0;
        uint sampleRate = 0, byteRate = 0;
        int dataOffset = 0, dataLength = 0;
        for (long offset = 12; offset < riffEnd;)
        {
            if (riffEnd - offset < 8) throw Invalid();
            var chunk = bytes.Slice((int)offset, 8);
            var size = BinaryPrimitives.ReadUInt32LittleEndian(chunk[4..]);
            var start = offset + 8;
            var end = start + size;
            var next = end + (size % 2);
            if (next > riffEnd) throw Invalid();
            if (chunk[..4].SequenceEqual("fmt "u8))
            {
                if (formatFound || size < 16 || size == 17) throw Invalid();
                var fmt = bytes.Slice((int)start, (int)size);
                if (size >= 18 && BinaryPrimitives.ReadUInt16LittleEndian(fmt[16..]) > size - 18)
                    throw Invalid();
                encoding = BinaryPrimitives.ReadUInt16LittleEndian(fmt);
                numChannels = BinaryPrimitives.ReadUInt16LittleEndian(fmt[2..]);
                sampleRate = BinaryPrimitives.ReadUInt32LittleEndian(fmt[4..]);
                byteRate = BinaryPrimitives.ReadUInt32LittleEndian(fmt[8..]);
                blockAlign = BinaryPrimitives.ReadUInt16LittleEndian(fmt[12..]);
                bitsPerSample = BinaryPrimitives.ReadUInt16LittleEndian(fmt[14..]);
                formatFound = true;
            }
            else if (chunk[..4].SequenceEqual("data"u8))
            {
                if (dataFound) throw Invalid();
                dataOffset = (int)start;
                dataLength = (int)size;
                dataFound = true;
            }
            offset = next;
        }
        var bytesPerSample = bitsPerSample / 8 * numChannels;
        if (!formatFound || !dataFound || dataLength == 0 || encoding != 1 ||
            numChannels == 0 || sampleRate == 0 || bitsPerSample is not (8 or 16 or 24 or 32) ||
            blockAlign != bytesPerSample || byteRate != (long)sampleRate * bytesPerSample ||
            dataLength % bytesPerSample != 0) throw Invalid();

        var pcmData = bytes.Slice(dataOffset, dataLength);
        var totalSamples = pcmData.Length / bytesPerSample;
        var chunkSamples = (long)chunkSeconds * sampleRate;

        if (totalSamples <= chunkSamples) return null;

        var numChunks = (totalSamples + chunkSamples - 1) / chunkSamples;
        var duration = (double)totalSamples / sampleRate;
        Console.WriteLine($"  Audio is {duration:F1}s — splitting into {numChunks} chunks of {chunkSeconds}s");

        var tmpDir = Path.Combine(Path.GetTempPath(), $"whisper-chunks-{Guid.NewGuid():N}");
        Directory.CreateDirectory(tmpDir);
        var chunkPaths = new List<string>();

        try
        {
            for (var i = 0; i < numChunks; i++)
            {
                var startByte = (int)(i * chunkSamples * bytesPerSample);
                var endByte = (int)Math.Min((long)startByte + chunkSamples * bytesPerSample, pcmData.Length);
                var chunkLen = endByte - startByte;

                var header = new byte[headerSize];
                System.Text.Encoding.ASCII.GetBytes("RIFF").CopyTo(header, 0);
                BinaryPrimitives.WriteUInt32LittleEndian(header.AsSpan(4), (uint)(36L + chunkLen + chunkLen % 2));
                System.Text.Encoding.ASCII.GetBytes("WAVE").CopyTo(header, 8);
                System.Text.Encoding.ASCII.GetBytes("fmt ").CopyTo(header, 12);
                BinaryPrimitives.WriteUInt32LittleEndian(header.AsSpan(16), 16);
                BinaryPrimitives.WriteUInt16LittleEndian(header.AsSpan(20), 1);
                BinaryPrimitives.WriteUInt16LittleEndian(header.AsSpan(22), numChannels);
                BinaryPrimitives.WriteUInt32LittleEndian(header.AsSpan(24), sampleRate);
                BinaryPrimitives.WriteUInt32LittleEndian(header.AsSpan(28), byteRate);
                BinaryPrimitives.WriteUInt16LittleEndian(header.AsSpan(32), blockAlign);
                BinaryPrimitives.WriteUInt16LittleEndian(header.AsSpan(34), bitsPerSample);
                System.Text.Encoding.ASCII.GetBytes("data").CopyTo(header, 36);
                BinaryPrimitives.WriteUInt32LittleEndian(header.AsSpan(40), (uint)chunkLen);

                var chunkPath = Path.Combine(tmpDir, $"chunk-{i}.wav");
                using var fs = File.Create(chunkPath);
                fs.Write(header);
                fs.Write(pcmData.Slice(startByte, chunkLen));
                if (chunkLen % 2 != 0) fs.WriteByte(0);
                chunkPaths.Add(chunkPath);
            }
        }
        catch
        {
            Directory.Delete(tmpDir, recursive: true);
            throw;
        }

        return chunkPaths;
    }
}