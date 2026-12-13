[CmdletBinding()]
param(
    [string]$DotNetPath = "dotnet",
    [string]$LogPath = (Join-Path ([System.IO.Path]::GetTempPath()) "foundry-npu-validation-$(Get-Date -Format 'yyyyMMdd-HHmmssfff').log")
)

$ErrorActionPreference = "Stop"
$csproj = Join-Path $PSScriptRoot "csharp\csharp.csproj"
$samples = @("chat", "agent", "rag", "multi", "eval", "whisper", "toolcall")
$architecture = [System.Runtime.InteropServices.RuntimeInformation]::OSArchitecture
$os = [System.Runtime.InteropServices.RuntimeInformation]::OSDescription

if (-not (Test-Path -LiteralPath $csproj -PathType Leaf)) {
    throw "Project not found: $csproj"
}
if (-not (Get-Command $DotNetPath -ErrorAction SilentlyContinue)) {
    throw ".NET executable not found: $DotNetPath"
}

@(
    "Foundry Local NPU validation"
    "Date: $(Get-Date -Format o)"
    "OS: $os"
    "Architecture: $architecture"
    "Project: $csproj"
    "Model downloads may be required by the samples."
    "NPU indicators in logs are not proof that inference ran on the NPU."
    ""
    "--- Build ---"
) | Set-Content -LiteralPath $LogPath -Encoding UTF8

Write-Host "Building the workshop project. Output is saved to $LogPath"
try {
    $ErrorActionPreference = "Continue"
    $buildOutput = & $DotNetPath build $csproj --nologo 2>&1
    $buildExitCode = $LASTEXITCODE
} finally {
    $ErrorActionPreference = "Stop"
}
$buildOutput | Out-String | Add-Content -LiteralPath $LogPath -Encoding UTF8
if ($buildExitCode -ne 0) {
    Add-Content -LiteralPath $LogPath -Encoding UTF8 -Value "Build failed with exit code $buildExitCode; samples were not run."
    Write-Error "Build failed with exit code $buildExitCode; see $LogPath."
    exit $buildExitCode
}

$summary = foreach ($sample in $samples) {
    Write-Host "Running sample: $sample"
    Add-Content -LiteralPath $LogPath -Encoding UTF8 -Value "`n--- Sample: $sample ---"
    try {
        $ErrorActionPreference = "Continue"
        $output = & $DotNetPath run --no-build --project $csproj -- $sample 2>&1
        $exitCode = $LASTEXITCODE
    } finally {
        $ErrorActionPreference = "Stop"
    }
    $output | Out-String | Add-Content -LiteralPath $LogPath -Encoding UTF8
    $text = $output | Out-String
    [PSCustomObject]@{
        Sample = $sample
        ExitCode = $exitCode
        NpuIndicator = $text -match "(?i)qnn-npu|QNNExecutionProvider|NPUExecutionProvider"
    }
}

Add-Content -LiteralPath $LogPath -Encoding UTF8 -Value "`n--- Summary ---"
$summary | Format-Table -AutoSize | Out-String | Add-Content -LiteralPath $LogPath -Encoding UTF8
Add-Content -LiteralPath $LogPath -Encoding UTF8 -Value "Check the selected model and runtime logs on the target hardware; this script does not prove NPU execution or that a historical workaround is still needed."
$summary | Format-Table -AutoSize
Write-Host "Validation log: $LogPath"

if (@($summary | Where-Object { $_.ExitCode -ne 0 }).Count -gt 0) {
    exit 1
}
