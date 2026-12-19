# AI animation course setup for Windows 10/11 (PowerShell 5.1+).
#   -CheckOnly   report what is installed, change nothing
#   -Skip a,b    leave out tools by name (see the table)
#   -InstallDir  folder for the Blender MCP add-on download
param(
    [switch]$CheckOnly,
    [string[]]$Skip = @(),
    [string]$InstallDir = "$HOME\animation-course-tools"
)
$ErrorActionPreference = 'Continue'
# With -File, "-Skip Blender,LMMS" arrives as one string; split it.
$Skip = @($Skip | ForEach-Object { $_ -split ',' } | ForEach-Object { $_.Trim() } | Where-Object { $_ })

function Refresh-Path {
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' +
                [Environment]::GetEnvironmentVariable('Path', 'User')
}

function Find-Exe([string]$name, [string[]]$extra = @()) {
    $c = Get-Command $name -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($c -and $c.Source -notmatch 'WindowsApps\\python') { return $c.Source }
    foreach ($p in $extra) {
        $hit = Get-ChildItem -Path $p -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($hit) { return $hit.FullName }
    }
    return $null
}

$blenderGlob = @("$env:ProgramFiles\Blender Foundation\Blender*\blender.exe") +
    @(Get-PSDrive -PSProvider FileSystem | ForEach-Object { "$($_.Root)Blender*\blender.exe"; "$($_.Root)Blender*\blender-*\blender.exe" })
$uvGlob      = @("$env:APPDATA\Python\Python3*\Scripts\uvx.exe", "$HOME\.local\bin\uvx.exe")
$lmmsGlob    = @("$env:ProgramFiles\LMMS\lmms.exe", "${env:ProgramFiles(x86)}\LMMS\lmms.exe") +
    @(Get-PSDrive -PSProvider FileSystem | ForEach-Object { "$($_.Root)LMMS\lmms.exe" })
$robloxGlob  = @("$env:LOCALAPPDATA\Roblox\Versions\*\RobloxStudioBeta.exe")

# Name, command to find, winget id, extra install folders
$tools = @(
    @{ Name='Git';        Cmd='git';     Id='Git.Git';                   Extra=@() },
    @{ Name='Python';     Cmd='python';  Id='Python.Python.3.12';        Extra=@() },
    @{ Name='Node';       Cmd='node';    Id='OpenJS.NodeJS.LTS';         Extra=@() },
    @{ Name='FFmpeg';     Cmd='ffmpeg';  Id='Gyan.FFmpeg';               Extra=@() },
    @{ Name='uv';         Cmd='uvx';     Id='astral-sh.uv';              Extra=$uvGlob },
    @{ Name='Blender';    Cmd='blender'; Id='BlenderFoundation.Blender'; Extra=$blenderGlob },
    @{ Name='LMMS';       Cmd='lmms';    Id='LMMS.LMMS';                 Extra=$lmmsGlob },
    @{ Name='ClaudeCode'; Cmd='claude';  Id='Anthropic.ClaudeCode';      Extra=@() }
)
$pyPackages = @('pillow', 'numpy', 'midiutil', 'edge-tts')
$pyImports  = @{ 'pillow'='PIL'; 'numpy'='numpy'; 'midiutil'='midiutil'; 'edge-tts'='edge_tts' }

function Show-Status {
    $rows = @()
    foreach ($t in $tools) {
        $p = Find-Exe $t.Cmd $t.Extra
        $state = if ($Skip -contains $t.Name) { 'skipped' } elseif ($p) { 'OK' } else { 'MISSING' }
        $rows += [pscustomobject]@{ Tool=$t.Name; Status=$state; Where=$p }
    }
    $py = Find-Exe 'python'
    foreach ($pkg in $pyPackages) {
        $state = 'MISSING'
        if ($py) {
            & $py -c "import $($pyImports[$pkg])" 2>$null
            if ($LASTEXITCODE -eq 0) { $state = 'OK' }
        } else { $state = 'needs Python' }
        $rows += [pscustomobject]@{ Tool="py:$pkg"; Status=$state; Where='' }
    }
    $rs = Find-Exe 'RobloxStudioBeta' $robloxGlob
    $rows += [pscustomobject]@{ Tool='RobloxStudio'; Status=$(if ($rs) {'OK'} else {'MANUAL (create.roblox.com)'}); Where=$rs }
    $mcpBat = "$env:LOCALAPPDATA\Roblox\mcp.bat"
    $rows += [pscustomobject]@{ Tool='Roblox mcp.bat'; Status=$(if (Test-Path $mcpBat) {'OK'} else {'after Studio install'}); Where=$mcpBat }
    $addon = Join-Path $InstallDir 'blender-mcp\addon.py'
    $rows += [pscustomobject]@{ Tool='BlenderMCP addon.py'; Status=$(if (Test-Path $addon) {'downloaded (install in Blender)'} else {'MISSING'}); Where=$addon }

    $claude = Find-Exe 'claude'
    if ($claude) {
        $list = (& $claude mcp list 2>$null) -join "`n"
        foreach ($m in @('blender', 'Roblox_Studio')) {
            $rows += [pscustomobject]@{ Tool="mcp:$m"; Status=$(if ($list -match "(?m)^$m") {'OK'} else {'MISSING'}); Where='' }
        }
    }
    if (Get-Command python -ErrorAction SilentlyContinue | Where-Object { $_.Source -match 'WindowsApps' }) {
        Write-Warning 'The Microsoft Store "python" alias is on PATH. Turn it off in Settings > Apps > Advanced app settings > App execution aliases.'
    }
    $rows | Format-Table -AutoSize | Out-String -Width 200 | Write-Host
    $free = [math]::Round((Get-PSDrive C).Free / 1GB, 1)
    Write-Host "Free space on C: $free GB (Blender + Roblox Studio need about 3 GB)"
}

Write-Host "`n== AI animation course: current state ==" -ForegroundColor Cyan
Show-Status
if ($CheckOnly) { return }

if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
    Write-Error 'winget is missing. Install "App Installer" from the Microsoft Store, then run this again.'
    return
}

foreach ($t in $tools) {
    if ($Skip -contains $t.Name) { continue }
    if (Find-Exe $t.Cmd $t.Extra) { continue }
    Write-Host "`n-- Installing $($t.Name) ($($t.Id))" -ForegroundColor Yellow
    winget install --id $t.Id --exact --silent --accept-package-agreements --accept-source-agreements
    if ($LASTEXITCODE -ne 0) { Write-Warning "$($t.Name) install returned code $LASTEXITCODE" }
    Refresh-Path
}

$py = Find-Exe 'python'
if ($py) {
    Write-Host "`n-- Python packages: $($pyPackages -join ', ')" -ForegroundColor Yellow
    & $py -m pip install --user --upgrade $pyPackages
} else {
    Write-Warning 'Python not found yet. Open a new terminal and run this script again for the Python packages.'
}

$addonDir = Join-Path $InstallDir 'blender-mcp'
$addon = Join-Path $addonDir 'addon.py'
if (-not ($Skip -contains 'Blender') -and -not (Test-Path $addon)) {
    New-Item -ItemType Directory -Force $addonDir | Out-Null
    try {
        Invoke-WebRequest 'https://raw.githubusercontent.com/ahujasid/blender-mcp/main/addon.py' -OutFile $addon -UseBasicParsing
        Write-Host "Blender MCP add-on saved to $addon (install it in Blender: Edit > Preferences > Add-ons > Install from Disk)"
    } catch { Write-Warning "Could not download the Blender MCP add-on: $_" }
}

$claude = Find-Exe 'claude'
if ($claude) {
    $list = (& $claude mcp list 2>$null) -join "`n"
    $uvx = Find-Exe 'uvx'
    if ($uvx -and -not ($Skip -contains 'Blender') -and $list -notmatch '(?m)^blender') {
        & $claude mcp add blender --scope user -- $uvx blender-mcp
    }
    if ($list -notmatch '(?m)^Roblox_Studio') {
        & $claude mcp add Roblox_Studio --scope user -- cmd.exe /c "$env:LOCALAPPDATA\Roblox\mcp.bat"
    }
} else {
    Write-Warning 'Claude Code not found yet. Open a new terminal and run this script again to add the MCP servers.'
}

Write-Host "`n== After install ==" -ForegroundColor Cyan
Refresh-Path
Show-Status
Write-Host "`nOpen a NEW terminal, then do the manual steps in SKILL.md (Roblox Studio, Studio MCP toggle, Blender add-on, claude sign-in)."
