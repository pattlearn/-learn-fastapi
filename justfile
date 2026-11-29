set windows-shell := ["powershell.exe", "-NoLogo", "-NoProfile", "-Command"]
set script-interpreter := ["powershell.exe", "-NoLogo", "-NoProfile"]
set dotenv-load := true
set quiet := true

default:
    @just --list

run-dev:
    uv run fastapi dev src/app/main.py

# Create a starter .env file and the SQLite database file
[script]
setup:
    # 1. Create .env
    if (Test-Path .env) {
        Write-Host ".env already exists, skipping"
    } else {
        $lines = @(
            "DB_PATH=src/database/db.sqlite"
        )
        Set-Content -Path .env -Value $lines -Encoding ascii
        Write-Host "Created .env"
    }

    # 2. Create the database file at DB_PATH
    $dbLine = Select-String -Path .env -Pattern '^\s*DB_PATH\s*=\s*(.+?)\s*$' | Select-Object -First 1
    $dbPath = if ($dbLine) { $dbLine.Matches[0].Groups[1].Value } else { "src/database/db.sqlite" }

    if (Test-Path $dbPath) {
        Write-Host "$dbPath already exists, skipping"
    } else {
        $dbDir = Split-Path $dbPath -Parent
        if ($dbDir) { New-Item -ItemType Directory -Force -Path $dbDir | Out-Null }
        New-Item -ItemType File -Path $dbPath | Out-Null
        Write-Host "Created $dbPath"
    }
