$ErrorActionPreference = "Stop"
$testDirectory = Join-Path ([System.IO.Path]::GetTempPath()) "foundry-npu-test-$([guid]::NewGuid())"
$fakeDotNet = Join-Path $testDirectory "fake-dotnet.ps1"
$script = Join-Path (Split-Path $PSScriptRoot -Parent) "validate-npu-workaround.ps1"
$shell = (Get-Process -Id $PID).Path
$previousScenario = $env:FOUNDRY_NPU_TEST_SCENARIO
$logs = @("success.log", "build-failure.log", "sample-failure.log")

New-Item -ItemType Directory -Path $testDirectory | Out-Null
try {
    @'
param([Parameter(ValueFromRemainingArguments)]$Arguments)
if ($Arguments[0] -eq "build") {
    if ($env:FOUNDRY_NPU_TEST_SCENARIO -eq "build-failure") {
        [Console]::Error.WriteLine("Simulated build failure")
        exit 1
    }
    Write-Output "Build succeeded"
    exit 0
}
$sample = $Arguments[-1]
if ($sample -eq "agent") { Write-Output "QNNExecutionProvider" }
if ($sample -eq "eval" -and $env:FOUNDRY_NPU_TEST_SCENARIO -eq "sample-failure") {
    [Console]::Error.WriteLine("Simulated sample failure")
    exit 1
}
exit 0
'@ | Set-Content -LiteralPath $fakeDotNet -Encoding UTF8

    foreach ($scenario in @("success", "build-failure", "sample-failure")) {
        $env:FOUNDRY_NPU_TEST_SCENARIO = $scenario
        $log = Join-Path $testDirectory "$scenario.log"
        try {
            $ErrorActionPreference = "Continue"
            & $shell -NoProfile -File $script -DotNetPath $fakeDotNet -LogPath $log 2>&1 | Out-Null
            $result = $LASTEXITCODE
        } finally {
            $ErrorActionPreference = "Stop"
        }
        $text = Get-Content -LiteralPath $log -Raw
        if ($text.Contains([char]0)) { throw "Log contains invalid text encoding." }
        if ($scenario -eq "success") {
            if ($result -ne 0) { throw "Expected success, got exit code $result." }
            foreach ($sample in @("chat", "agent", "rag", "multi", "eval", "whisper", "toolcall")) {
                if (-not $text.Contains("--- Sample: $sample ---")) { throw "Missing sample: $sample." }
            }
            if ($text -notmatch "agent\s+0\s+True") { throw "NPU log indicator was not reported." }
        } elseif ($result -eq 0) {
            throw "Expected $scenario to fail."
        } elseif ($scenario -eq "build-failure" -and $text.Contains("--- Sample:")) {
            throw "Samples ran after the build failed."
        }
    }

    Write-Host "NPU validation script tests passed."
} finally {
    $env:FOUNDRY_NPU_TEST_SCENARIO = $previousScenario
    foreach ($name in @("fake-dotnet.ps1") + $logs) {
        $file = Join-Path $testDirectory $name
        if (Test-Path -LiteralPath $file) { Remove-Item -LiteralPath $file }
    }
    Remove-Item -LiteralPath $testDirectory
}
