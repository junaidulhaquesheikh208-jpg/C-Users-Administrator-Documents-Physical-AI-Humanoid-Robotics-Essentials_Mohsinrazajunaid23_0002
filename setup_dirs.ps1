# Safely create directories for Claude Code
$dirs = @(
    "$HOME\.claude-code-router",
    "$HOME\.claude"
)

foreach ($dir in $dirs) {
    if (-not (Test-Path -Path $dir)) {
        try {
            New-Item -ItemType Directory -Path $dir -Force | Out-Null
            Write-Host "Created directory: $dir" -ForegroundColor Green
        }
        catch {
            Write-Error "Failed to create directory $dir : $_"
        }
    } else {
        Write-Host "Directory already exists: $dir" -ForegroundColor Gray
    }
}
