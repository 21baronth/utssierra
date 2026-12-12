param([Parameter(Position = 0)][string]$GameFolder,
      [Parameter(Mandatory = $true)][string]$SourcePak)

$ErrorActionPreference = 'Stop'
$release = 'UnderTheSand_SIERRA98_v1.0.5_2_P.pak'
$expectedHash = '4D2089554F4EF8E8E8AE129B2040E8AFC4F97E85EC5E0AD3E9F5118233519D97'
$stockPak = 'UnderTheSandREDUX\Content\Paks\UnderTheSandREDUX-WindowsNoEditor.pak'

function Test-GameFolder([string]$Folder) {
    return ($Folder -and (Test-Path -LiteralPath (Join-Path $Folder $stockPak) -PathType Leaf))
}

function Get-PakHash([string]$Path) {
    $stream = [IO.File]::OpenRead($Path)
    try {
        $sha = [Security.Cryptography.SHA256]::Create()
        try {
            return [BitConverter]::ToString($sha.ComputeHash($stream)).Replace('-', '')
        }
        finally {
            $sha.Dispose()
        }
    }
    finally {
        $stream.Dispose()
    }
}

try {
    if (-not $GameFolder) {
        $candidates = @($PSScriptRoot, 'D:\SteamLibrary\steamapps\common\UNDER the SAND')
        $steam = (Get-ItemProperty -Path HKCU:\Software\Valve\Steam -Name SteamPath -ErrorAction SilentlyContinue).SteamPath
        if ($steam) {
            $candidates += Join-Path $steam 'steamapps\common\UNDER the SAND'
        }
        $GameFolder = $candidates | Where-Object { Test-GameFolder $_ } | Select-Object -First 1
        if (-not $GameFolder) {
            $GameFolder = (Read-Host 'Enter the UNDER the SAND game folder').Trim('"')
        }
    }
    if (-not (Test-GameFolder $GameFolder)) {
        throw "The base game PAK was not found in '$GameFolder'."
    }
    if (Get-Process -Name 'UnderTheSandREDUX*' -ErrorAction SilentlyContinue) {
        throw 'Close UNDER the SAND before running the installer.'
    }

    $source = $SourcePak
    if ((Get-PakHash $source) -ne $expectedHash) {
        throw 'The bundled Sierra PAK failed its integrity check. Extract the complete ZIP again.'
    }
    $contentDir = (Resolve-Path -LiteralPath (Join-Path $GameFolder 'UnderTheSandREDUX\Content')).Path
    $pakDir = Join-Path $contentDir 'Paks'
    $destination = Join-Path $pakDir $release
    $retired = @('^UnderTheSand_SIERRA98_v[\d.]+_2_P(?:\s*\(\d+\))?\.pak$',
                 '^UnderTheSand_SIERRA98_WorldDiscovery_v[\d.]+_4_P\.pak$',
                 '^UnderTheSand_SIERRA99_v[\d.]+_Bodywork_5_P\.pak$',
                 '^UnderTheSand_SIERRA99_FuelCap_v[\d.]+_6_P\.pak$',
                 '^UnderTheSand_BaronsUnderTheTweaksAndFixes_SIERRA_Compat_v\d+\.\d+\.\d+(?:-[\w.-]+)?_for_v(?!1\.0\.5_)\d+(?:\.\d+)+_3_P\.pak$') -join '|'
    $stage = Join-Path $pakDir ('.sierra-' + [Guid]::NewGuid().ToString('N') + '.tmp')
    $lockPath = Join-Path $pakDir '.sierra-install.lock'
    $lock = [IO.FileStream]::new($lockPath, [IO.FileMode]::CreateNew, [IO.FileAccess]::ReadWrite,
        [IO.FileShare]::None, 4096, [IO.FileOptions]::DeleteOnClose)
    $moved = New-Object 'System.Collections.Generic.List[System.IO.FileInfo]'
    $backupDir = Join-Path (Join-Path $contentDir 'SierraBackups') ('installer-' + [Guid]::NewGuid().ToString('N'))
    try {
        $alreadyInstalled = (Test-Path -LiteralPath $destination -PathType Leaf) -and
            ((Get-PakHash $destination) -eq $expectedHash)
        if (-not $alreadyInstalled) {
            Copy-Item -LiteralPath $source -Destination $stage
            if ((Get-PakHash $stage) -ne $expectedHash) {
                throw 'The staged PAK failed its integrity check.'
            }
        }

        $oldPaks = Get-ChildItem -LiteralPath $pakDir -File -Filter '*.pak' | Where-Object {
            $_.Name -match $retired -and (-not $alreadyInstalled -or $_.Name -ne $release)
        }
        foreach ($old in $oldPaks) {
            if ($moved.Count -eq 0) {
                New-Item -Path $backupDir -ItemType Directory -Force | Out-Null
            }
            Move-Item -LiteralPath $old.FullName -Destination (Join-Path $backupDir $old.Name)
            $moved.Add($old)
        }
        if (-not $alreadyInstalled) {
            Move-Item -LiteralPath $stage -Destination $destination
        }
    }
    catch {
        for ($i = $moved.Count - 1; $i -ge 0; $i--) {
            $old = $moved[$i]
            try {
                Move-Item -LiteralPath (Join-Path $backupDir $old.Name) -Destination $old.FullName
            }
            catch {
                [Console]::Error.WriteLine("Could not restore $($old.Name). The backup is in '$backupDir'.")
            }
        }
        throw
    }
    finally {
        try {
            if (Test-Path -LiteralPath $stage) {
                Remove-Item -LiteralPath $stage
            }
        }
        finally {
            $lock.Dispose()
        }
    }

    Write-Host "Sierra v1.0.5 is installed in '$pakDir'."
    if ($moved.Count) {
        Write-Host "Previous Sierra files were backed up to '$backupDir'."
    }
}
catch {
    [Console]::Error.WriteLine($_.Exception.Message)
    exit 1
}
