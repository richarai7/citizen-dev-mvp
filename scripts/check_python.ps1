# Simple helper to check Python/py availability on Windows
Write-Host "Checking for 'python'..."
try {
    $p = & python --version 2>&1
    Write-Host "python -> $p"
} catch {
    Write-Host "python not found in PATH"
}

Write-Host "Checking for 'py' launcher..."
try {
    $q = & py -3 --version 2>&1
    Write-Host "py -> $q"
} catch {
    Write-Host "py launcher not found"
}
Write-Host "If neither is found, install Python 3.11 from https://www.python.org/downloads/windows/ and ensure 'Add Python to PATH' is selected."

# Offer to search common install locations and add a discovered Python folder to the USER PATH
function Find-LocalPythonFolders {
    $searchRoots = @(
        "$env:LOCALAPPDATA\Programs\Python",
        "$env:ProgramFiles\Python",
        "$env:ProgramFiles(x86)\Python",
        "$env:LOCALAPPDATA\Programs\Python\Python*",
        "$env:ProgramFiles\Python*",
        "$env:ProgramFiles(x86)\Python*"
    )

    $folders = @()
    foreach ($root in $searchRoots) {
        try {
            $resolved = Get-ChildItem -Path $root -Directory -ErrorAction SilentlyContinue
            foreach ($r in $resolved) {
                # look for python.exe under the folder (one or two levels deep)
                $exe = Get-ChildItem -Path $r.FullName -Filter python.exe -Recurse -Depth 2 -ErrorAction SilentlyContinue
                foreach ($e in $exe) { $folders += $e.DirectoryName }
            }
        } catch { }
    }

    return $folders | Select-Object -Unique
}

function Add-UserPathEntry {
    param(
        [string]$PathToAdd
    )
    if (-not (Test-Path $PathToAdd)) {
        Write-Host "Path does not exist: $PathToAdd"; return $false
    }

    $current = [Environment]::GetEnvironmentVariable('PATH', 'User')
    $parts = @()
    if ($current) { $parts = $current.Split(';') | Where-Object { $_ -ne '' } }

    if ($parts -contains $PathToAdd) {
        Write-Host "Path already present in user PATH."
        return $true
    }

    $new = if ($current) { "$current;$PathToAdd" } else { $PathToAdd }
    [Environment]::SetEnvironmentVariable('PATH', $new, 'User')
    Write-Host "Added $PathToAdd to user PATH. Restart your shell to pick up changes."
    return $true
}

# Only offer to fix PATH if neither 'python' nor 'py' were found
if (($p -like '*not found*' -or -not $p) -and ($q -like '*not found*' -or -not $q)) {
    Write-Host "Would you like me to search common install locations and offer to add a discovered Python folder to your USER PATH? (Y/N)"
    $resp = Read-Host
    if ($resp -and $resp.Trim().ToUpper().StartsWith('Y')) {
        $found = Find-LocalPythonFolders
        if (-not $found -or $found.Count -eq 0) {
            Write-Host "No local python.exe found in common locations. You can re-run the python.org installer and check 'Add Python to PATH' or tell me where Python is installed."
        } else {
            Write-Host "Found the following candidate Python folders:"
            for ($i = 0; $i -lt $found.Count; $i++) { Write-Host "[$i]  $($found[$i])" }
            Write-Host "Enter the number of the folder you'd like to add to PATH (or press Enter to cancel):"
            $sel = Read-Host
            if ($sel -match '^[0-9]+$') {
                $idx = [int]$sel
                if ($idx -ge 0 -and $idx -lt $found.Count) {
                    Add-UserPathEntry -PathToAdd $found[$idx]
                } else { Write-Host "Invalid selection." }
            } else {
                Write-Host "Cancelled. No changes made."
            }
        }
    } else {
        Write-Host "Skipped PATH search."
    }
}
