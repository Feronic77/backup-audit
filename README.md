# Backup Audit

[Open the public browser demo](https://feronic77.github.io/backup-audit/). The demo runs the original Python functions in a browser worker, with synthetic fixtures.

## Local browser interface

Open PowerShell in this repository and run:

```powershell
python .\workbench\server.py
```

When PowerShell prints **Backup Audit is ready**, open <http://127.0.0.1:8014>. The browser interface runs the same Python functions as the command-line tool. Python 3.11 or later is required.

## Command-line demo

```powershell
$auditManifest = Join-Path ([System.IO.Path]::GetTempPath()) ("backup-audit-" + [guid]::NewGuid() + ".json")
python .\audit.py snapshot .\original $auditManifest
python .\audit.py verify .\restored $auditManifest
```

The verifier reports `old.txt` missing, `notes.txt` modified, and `new.txt` added. It compares file content against a trusted SHA-256 baseline.
