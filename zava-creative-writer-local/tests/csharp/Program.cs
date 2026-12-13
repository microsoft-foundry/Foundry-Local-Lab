using System.Reflection;

if (args.Length != 2)
    throw new ArgumentException("Pass the console and web assembly paths.");

foreach (var path in args)
{
    var assembly = Assembly.LoadFrom(Path.GetFullPath(path));
    var parse = assembly.GetType("EditorDecision", throwOnError: true)!
        .GetMethod("Parse", BindingFlags.Public | BindingFlags.Static)!;

    foreach (var raw in new[] { """{"decision":"accept"}""", """{"decision":"REVISE"}""" })
    {
        if (parse.Invoke(null, [raw]) is null)
            throw new Exception($"Valid decision rejected by {path}: {raw}");
    }

    foreach (var raw in new[] { "", "not json", "null", "[]", "{}", """{"decision":null}""",
                               """{"decision":1}""", """{"decision":"unknown"}""",
                               """{"decision":"revise later"}""" })
    {
        try
        {
            parse.Invoke(null, [raw]);
            throw new Exception($"Invalid decision accepted by {path}: {raw}");
        }
        catch (TargetInvocationException ex) when (ex.InnerException is InvalidOperationException error &&
                                                     error.Message.Contains("Invalid editor response"))
        {
        }
    }

    Console.WriteLine($"Editor decision tests passed: {path}");
}
