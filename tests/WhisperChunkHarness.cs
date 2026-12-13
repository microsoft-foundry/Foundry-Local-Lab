using System.Reflection;
using System.Text.Json;
using Examples;

try
{
    var method = typeof(WhisperTranscription).GetMethod("SplitWavIntoChunks",
        BindingFlags.NonPublic | BindingFlags.Static)!;
    var paths = (List<string>?)method.Invoke(null, [args[0]]);
    Console.WriteLine(JsonSerializer.Serialize(paths));
}
catch (TargetInvocationException error)
{
    Console.Error.WriteLine(error.InnerException);
    Environment.ExitCode = 1;
}
