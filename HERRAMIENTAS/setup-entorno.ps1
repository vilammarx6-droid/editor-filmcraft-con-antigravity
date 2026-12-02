<#
.SYNOPSIS
    Configuración y portabilidad de la Suite ArtCraft (FilmCraft, EffectCraft, PhotoCraft, SoundCraft y suite extendida).

.DESCRIPTION
    1. Resuelve dinámicamente las rutas locales de la versión más reciente instalada para cada aplicación Craft.
    2. Valida los binarios CLI y configura las variables de entorno de usuario/proceso.
    3. Genera HERRAMIENTAS/config.local.json con todas las rutas detectadas.
    4. Genera .agents/mcp_config.template.json y .agents/mcp_config.json con los servidores MCP verificados.
#>

param(
    [string]$FilmCraftPath = "",
    [string]$EffectCraftPath = "",
    [string]$PhotoCraftPath = "",
    [string]$SoundCraftPath = "",
    [switch]$SincronizarGlobal
)

$ErrorActionPreference = "Stop"

Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host " [SETUP] Inicializacion de Suite ArtCraft Completa        " -ForegroundColor Cyan
Write-Host "==========================================================" -ForegroundColor Cyan

$repoRoot = (Resolve-Path "$PSScriptRoot\..").Path
$scratchTools = Join-Path $env:USERPROFILE ".gemini\antigravity\scratch\craft_tools"
$downloadsDir = Join-Path $env:USERPROFILE "Downloads"
Write-Host "-> Raiz del Repositorio: $repoRoot" -ForegroundColor Yellow

function Get-VersionTuple {
    param([string]$Text)
    if ($Text -match '(\d+)\.(\d+)\.(\d+)') {
        return ([int]$matches[1] * 1000000) + ([int]$matches[2] * 1000) + [int]$matches[3]
    }
    return 0
}

function Resolve-CraftBinaryPair {
    param(
        [string]$AppKey,
        [string]$CliExe,
        [string]$GuiExe,
        [string]$ExplicitPath = "",
        [string]$EnvVarCli = "",
        [string]$EnvVarHome = ""
    )

    $dirs = New-Object System.Collections.Generic.List[string]
    if ($ExplicitPath -and (Test-Path -LiteralPath $ExplicitPath)) {
        $item = Get-Item -LiteralPath $ExplicitPath
        $dirs.Add($(if ($item.PSIsContainer) { $item.FullName } else { $item.DirectoryName }))
    }

    # Escaneo dinámico ordenado por versión semántica descendente (más reciente primero)
    foreach ($baseRoot in @(
        (Join-Path $repoRoot "HERRAMIENTAS\bin\$AppKey"),
        (Join-Path $scratchTools $AppKey)
    )) {
        if (-not (Test-Path -LiteralPath $baseRoot)) { continue }
        $subDirs = Get-ChildItem -LiteralPath $baseRoot -Directory -ErrorAction SilentlyContinue |
            Sort-Object @{ Expression = { Get-VersionTuple $_.Name }; Descending = $true }, Name -Descending
        foreach ($sd in $subDirs) { $dirs.Add($sd.FullName) }
        $dirs.Add($baseRoot)
    }

    # Fallback a variables de entorno si no existe en rutas estándar
    if ($EnvVarCli) {
        $ev = [Environment]::GetEnvironmentVariable($EnvVarCli)
        if ($ev -and (Test-Path -LiteralPath $ev)) {
            $item = Get-Item -LiteralPath $ev
            $dirs.Add($(if ($item.PSIsContainer) { $item.FullName } else { $item.DirectoryName }))
        }
    }
    if ($EnvVarHome) {
        $eh = [Environment]::GetEnvironmentVariable($EnvVarHome)
        if ($eh -and (Test-Path -LiteralPath $eh)) {
            $dirs.Add($eh)
        }
    }

    $titleApp = (Get-Culture).TextInfo.ToTitleCase($AppKey.Replace("-", " ")).Replace(" ", "")
    $dirs.Add((Join-Path $env:ProgramFiles $titleApp))
    $dirs.Add((Join-Path $env:LOCALAPPDATA "Programs\$titleApp"))

    $cliFound = $null
    $guiFound = $null

    foreach ($candDir in $dirs) {
        if (-not $candDir -or -not (Test-Path -LiteralPath $candDir)) { continue }
        if ($CliExe -and -not $cliFound) {
            $c = Join-Path $candDir $CliExe
            if (Test-Path -LiteralPath $c) { $cliFound = (Resolve-Path -LiteralPath $c).Path }
        }
        if ($GuiExe -and -not $guiFound) {
            $g = Join-Path $candDir $GuiExe
            if (Test-Path -LiteralPath $g) { $guiFound = (Resolve-Path -LiteralPath $g).Path }
        }
        if (($cliFound -or -not $CliExe) -and ($guiFound -or -not $GuiExe)) { break }
    }

    return [PSCustomObject]@{
        App = $AppKey
        Cli = $cliFound
        Gui = $guiFound
    }
}

$fc = Resolve-CraftBinaryPair -AppKey "filmcraft" -CliExe "filmcraft-cli.exe" -GuiExe "filmcraft.exe" -ExplicitPath $FilmCraftPath -EnvVarHome "FILMCRAFT_HOME"
$ec = Resolve-CraftBinaryPair -AppKey "effectcraft" -CliExe "effectcraft-cli.exe" -GuiExe "effectcraft.exe" -ExplicitPath $EffectCraftPath -EnvVarCli "EFFECTCRAFT_CLI"
$pc = Resolve-CraftBinaryPair -AppKey "photocraft" -CliExe "photocraft-cli.exe" -GuiExe "photocraft.exe" -ExplicitPath $PhotoCraftPath -EnvVarCli "PHOTOCRAFT_CLI"
$sc = Resolve-CraftBinaryPair -AppKey "soundcraft" -CliExe "soundcraft-cli.exe" -GuiExe "soundcraft.exe" -ExplicitPath $SoundCraftPath -EnvVarCli "SOUNDCRAFT_CLI"
$vc = Resolve-CraftBinaryPair -AppKey "vectorcraft" -CliExe "vectorcraft-cli.exe" -GuiExe "vectorcraft.exe" -EnvVarCli "VECTORCRAFT_CLI"
$ac = Resolve-CraftBinaryPair -AppKey "anicraft" -CliExe "anicraft-cli.exe" -GuiExe "anicraft.exe" -EnvVarCli "ANICRAFT_CLI"
$dc = Resolve-CraftBinaryPair -AppKey "designcraft" -CliExe "designcraft-cli.exe" -GuiExe "designcraft.exe" -EnvVarCli "DESIGNCRAFT_CLI"
$dk = Resolve-CraftBinaryPair -AppKey "deckcraft" -CliExe "deckcraft-cli.exe" -GuiExe "deckcraft.exe" -EnvVarCli "DECKCRAFT_CLI"
$fg = Resolve-CraftBinaryPair -AppKey "figcraft" -CliExe "figcraft-cli.exe" -GuiExe "figcraft.exe" -EnvVarCli "FIGCRAFT_CLI"
$lc = Resolve-CraftBinaryPair -AppKey "lightcraft" -CliExe "lightcraft-cli.exe" -GuiExe "lightcraft.exe" -EnvVarCli "LIGHTCRAFT_CLI"
$pf = Resolve-CraftBinaryPair -AppKey "pdfcraft" -CliExe "pdfcraft-cli.exe" -GuiExe "pdfcraft.exe" -EnvVarCli "PDFCRAFT_CLI"
$cl = Resolve-CraftBinaryPair -AppKey "craft-launcher" -CliExe "" -GuiExe "artcraft-launcher.exe"

$allApps = @(
    @{ Pair = $fc; Env = "FILMCRAFT_CLI";   Required = $true  },
    @{ Pair = $ec; Env = "EFFECTCRAFT_CLI"; Required = $true  },
    @{ Pair = $pc; Env = "PHOTOCRAFT_CLI";  Required = $true  },
    @{ Pair = $sc; Env = "SOUNDCRAFT_CLI";  Required = $true  },
    @{ Pair = $vc; Env = "VECTORCRAFT_CLI"; Required = $false },
    @{ Pair = $ac; Env = "ANICRAFT_CLI";    Required = $false },
    @{ Pair = $dc; Env = "DESIGNCRAFT_CLI"; Required = $false },
    @{ Pair = $dk; Env = "DECKCRAFT_CLI";   Required = $false },
    @{ Pair = $fg; Env = "FIGCRAFT_CLI";    Required = $false },
    @{ Pair = $lc; Env = "LIGHTCRAFT_CLI";  Required = $false },
    @{ Pair = $pf; Env = "PDFCRAFT_CLI";    Required = $false }
)

foreach ($entry in $allApps) {
    $p = $entry.Pair
    if ($p.Cli) {
        Write-Host ("-> {0,-13} CLI: {1}" -f $p.App, $p.Cli) -ForegroundColor Green
        [System.Environment]::SetEnvironmentVariable($entry.Env, $p.Cli, "Process")
        [System.Environment]::SetEnvironmentVariable($entry.Env, $p.Cli, "User")
    } elseif ($entry.Required) {
        Write-Warning "No se encontro $($p.App) CLI en rutas conocidas."
    } else {
        Write-Host ("-> {0,-13} CLI: (no instalado)" -f $p.App) -ForegroundColor DarkGray
    }
    if ($p.Gui) {
        Write-Host ("   {0,-13} GUI: {1}" -f "", $p.Gui) -ForegroundColor DarkGreen
    }
}
if ($fc.Gui) {
    $fcHome = Split-Path -Parent $fc.Gui
    [System.Environment]::SetEnvironmentVariable("FILMCRAFT_HOME", $fcHome, "Process")
    [System.Environment]::SetEnvironmentVariable("FILMCRAFT_HOME", $fcHome, "User")
}
if ($cl.Gui) {
    Write-Host ("-> {0,-13} GUI: {1}" -f $cl.App, $cl.Gui) -ForegroundColor Green
}

# Validar EffectCraft con info --json
if ($ec.Cli) {
    try {
        $infoRaw = & "$($ec.Cli)" info --json 2>$null
        if ($LASTEXITCODE -eq 0 -and $infoRaw) {
            $infoJson = $infoRaw | ConvertFrom-Json
            Write-Host "  [OK] EffectCraft validado: Version $($infoJson.version) (Comandos: $($infoJson.commands), Efectos: $($infoJson.effects))" -ForegroundColor Green
        } else {
            Write-Warning "EffectCraft respondio pero fallo la validacion de info --json."
        }
    } catch {
        Write-Warning "Fallo al ejecutar effectcraft-cli info --json: $_"
    }
}

# Deteccion opcional de IA Local (VoiceStudio / OmniVoice + WhisperX + cache offline)
$vsProjectDir = Join-Path $env:APPDATA "VoiceStudio\runtime\project"
$vsVenvScripts = Join-Path $vsProjectDir ".venv\Scripts"
$vsGui = Join-Path $env:LOCALAPPDATA "Programs\VoiceStudio\VoiceStudio.exe"
$ovHfCache = Join-Path $env:LOCALAPPDATA "OmniVoice\hf_cache"
$vsPython = Join-Path $vsVenvScripts "python.exe"
$ovInfer = Join-Path $vsVenvScripts "omnivoice-infer.exe"
$ovBatch = Join-Path $vsVenvScripts "omnivoice-infer-batch.exe"
$ovDub = Join-Path $vsVenvScripts "omnivoice-dub.exe"
$wxCli = Join-Path $vsVenvScripts "whisperx.exe"

if (Test-Path -LiteralPath $ovInfer) {
    Write-Host ("-> {0,-13} CLI: {1}" -f "omnivoice", $ovInfer) -ForegroundColor Green
    if (Test-Path -LiteralPath $vsGui) {
        Write-Host ("   {0,-13} GUI: {1}" -f "", $vsGui) -ForegroundColor DarkGreen
    }
}

# Generar / Actualizar HERRAMIENTAS/config.local.json
$localConfig = [ordered]@{
    repo_root             = $repoRoot
    filmcraft_cli         = if ($fc.Cli) { $fc.Cli } else { "" }
    filmcraft_gui         = if ($fc.Gui) { $fc.Gui } else { "" }
    effectcraft_cli       = if ($ec.Cli) { $ec.Cli } else { "" }
    effectcraft_gui       = if ($ec.Gui) { $ec.Gui } else { "" }
    photocraft_cli        = if ($pc.Cli) { $pc.Cli } else { "" }
    photocraft_gui        = if ($pc.Gui) { $pc.Gui } else { "" }
    soundcraft_cli        = if ($sc.Cli) { $sc.Cli } else { "" }
    soundcraft_gui        = if ($sc.Gui) { $sc.Gui } else { "" }
    vectorcraft_cli       = if ($vc.Cli) { $vc.Cli } else { "" }
    vectorcraft_gui       = if ($vc.Gui) { $vc.Gui } else { "" }
    anicraft_cli          = if ($ac.Cli) { $ac.Cli } else { "" }
    anicraft_gui          = if ($ac.Gui) { $ac.Gui } else { "" }
    designcraft_cli       = if ($dc.Cli) { $dc.Cli } else { "" }
    designcraft_gui       = if ($dc.Gui) { $dc.Gui } else { "" }
    deckcraft_cli         = if ($dk.Cli) { $dk.Cli } else { "" }
    deckcraft_gui         = if ($dk.Gui) { $dk.Gui } else { "" }
    figcraft_cli          = if ($fg.Cli) { $fg.Cli } else { "" }
    figcraft_gui          = if ($fg.Gui) { $fg.Gui } else { "" }
    lightcraft_cli        = if ($lc.Cli) { $lc.Cli } else { "" }
    lightcraft_gui        = if ($lc.Gui) { $lc.Gui } else { "" }
    pdfcraft_cli          = if ($pf.Cli) { $pf.Cli } else { "" }
    pdfcraft_gui          = if ($pf.Gui) { $pf.Gui } else { "" }
    craft_launcher_gui    = if ($cl.Gui) { $cl.Gui } else { "" }
    voicestudio_gui       = if (Test-Path -LiteralPath $vsGui) { $vsGui } else { "" }
    omnivoice_project_dir = if (Test-Path -LiteralPath $vsProjectDir) { $vsProjectDir } else { "" }
    voicestudio_python    = if (Test-Path -LiteralPath $vsPython) { $vsPython } else { "" }
    omnivoice_infer       = if (Test-Path -LiteralPath $ovInfer) { $ovInfer } else { "" }
    omnivoice_infer_batch = if (Test-Path -LiteralPath $ovBatch) { $ovBatch } else { "" }
    omnivoice_dub         = if (Test-Path -LiteralPath $ovDub) { $ovDub } else { "" }
    whisperx_cli          = if (Test-Path -LiteralPath $wxCli) { $wxCli } else { "" }
    omnivoice_hf_cache    = if (Test-Path -LiteralPath $ovHfCache) { $ovHfCache } else { "" }
    ffmpeg_cmd            = "ffmpeg"
    python_cmd            = "python"
    port_bridge           = 8765
}

$configLocalPath = Join-Path $PSScriptRoot "config.local.json"
$localConfig | ConvertTo-Json -Depth 5 | Set-Content -Path $configLocalPath -Encoding UTF8
Write-Host "-> Generado: $configLocalPath" -ForegroundColor Green

function Build-CraftMcpMap {
    param(
        [string]$RootA,
        [string]$RootB,
        [string]$UserRoot,
        [switch]$UsePlaceholders
    )

    $pFc = if ($UsePlaceholders) { "{{FILMCRAFT_CLI}}" } else { $fc.Cli }
    $pEc = if ($UsePlaceholders) { "{{EFFECTCRAFT_CLI}}" } else { $ec.Cli }
    $pPc = if ($UsePlaceholders) { "{{PHOTOCRAFT_CLI}}" } else { $pc.Cli }
    $pSc = if ($UsePlaceholders) { "{{SOUNDCRAFT_CLI}}" } else { $sc.Cli }
    $pVc = if ($UsePlaceholders) { "{{VECTORCRAFT_CLI}}" } else { $vc.Cli }
    $pAc = if ($UsePlaceholders) { "{{ANICRAFT_CLI}}" } else { $ac.Cli }
    $pDc = if ($UsePlaceholders) { "{{DESIGNCRAFT_CLI}}" } else { $dc.Cli }
    $pDk = if ($UsePlaceholders) { "{{DECKCRAFT_CLI}}" } else { $dk.Cli }
    $pFg = if ($UsePlaceholders) { "{{FIGCRAFT_CLI}}" } else { $fg.Cli }
    $pLc = if ($UsePlaceholders) { "{{LIGHTCRAFT_CLI}}" } else { $lc.Cli }
    $pPf = if ($UsePlaceholders) { "{{PDFCRAFT_CLI}}" } else { $pf.Cli }

    $servers = [ordered]@{}
    if ($pFc) {
        $servers["filmcraft"] = @{
            command = $pFc
            args    = @("--bridge", "127.0.0.1:8765", "mcp")
        }
    }
    if ($pEc) {
        $servers["effectcraft"] = @{
            command = $pEc
            args    = @(
                "mcp", "--autosave",
                "--automation-read-root", $RootA,
                "--automation-read-root", $RootB,
                "--automation-write-root", $RootA,
                "--automation-write-root", $RootB
            )
        }
    }
    if ($pPc) {
        # photocraft solo admite un --automation-write-root, por eso apuntamos escritura a UserRoot (cubre Downloads y EditorVideo) o RootA
        $servers["photocraft"] = @{
            command = $pPc
            args    = @(
                "mcp",
                "--automation-read-root", $RootA,
                "--automation-read-root", $RootB,
                "--automation-write-root", $UserRoot
            )
        }
    }
    if ($pSc) {
        $servers["soundcraft"] = @{
            command = $pSc
            args    = @(
                "mcp",
                "--automation-read-root", $RootA,
                "--automation-read-root", $RootB,
                "--automation-write-root", $RootA,
                "--automation-write-root", $RootB
            )
        }
    }
    if ($pVc) {
        $servers["vectorcraft"] = @{
            command = $pVc
            args    = @(
                "mcp", "--headless",
                "--automation-read-root", $RootA,
                "--automation-read-root", $RootB,
                "--automation-write-root", $RootA,
                "--automation-write-root", $RootB
            )
        }
    }
    if ($pAc) {
        $servers["anicraft"] = @{
            command = $pAc
            args    = @("mcp")
        }
    }
    if ($pDc) {
        $servers["designcraft"] = @{
            command = $pDc
            args    = @(
                "mcp",
                "--automation-read-root", $RootA,
                "--automation-read-root", $RootB,
                "--automation-write-root", $RootA,
                "--automation-write-root", $RootB
            )
        }
    }
    if ($pDk) {
        $servers["deckcraft"] = @{
            command = $pDk
            args    = @(
                "mcp",
                "--automation-read-root", $RootA,
                "--automation-read-root", $RootB,
                "--automation-write-root", $RootA,
                "--automation-write-root", $RootB
            )
        }
    }
    if ($pFg) {
        $servers["figcraft"] = @{
            command = $pFg
            args    = @(
                "mcp",
                "--automation-read-root", $RootA,
                "--automation-read-root", $RootB,
                "--automation-write-root", $RootA,
                "--automation-write-root", $RootB
            )
        }
    }
    if ($pLc) {
        $servers["lightcraft"] = @{
            command = $pLc
            args    = @("mcp", "--compact")
        }
    }
    if ($pPf) {
        # pdfcraft solo admite un --automation-read-root y un --automation-write-root
        $servers["pdfcraft"] = @{
            command = $pPf
            args    = @(
                "mcp", "--compact",
                "--automation-read-root", $UserRoot,
                "--automation-write-root", $UserRoot
            )
        }
    }
    return $servers
}

# Generar .agents/mcp_config.template.json y .agents/mcp_config.json
$agentsDir = Join-Path $repoRoot ".agents"
$readB = if (Test-Path -LiteralPath $downloadsDir) { $downloadsDir } else { $repoRoot }
$userRoot = $env:USERPROFILE

if (Test-Path -LiteralPath $agentsDir) {
    $templateMcp = Join-Path $agentsDir "mcp_config.template.json"
    $tmpl = @{ mcpServers = (Build-CraftMcpMap -RootA "{{REPO_ROOT}}" -RootB "{{USER_DOWNLOADS}}" -UserRoot "{{USER_HOME}}" -UsePlaceholders) }
    $tmpl | ConvertTo-Json -Depth 6 | Set-Content -Path $templateMcp -Encoding UTF8
    Write-Host "-> Plantilla MCP actualizada: $templateMcp" -ForegroundColor Gray

    $mcpPath = Join-Path $agentsDir "mcp_config.json"
    $finalMcp = @{ mcpServers = (Build-CraftMcpMap -RootA $repoRoot -RootB $readB -UserRoot $userRoot) }
    $finalMcp | ConvertTo-Json -Depth 6 | Set-Content -Path $mcpPath -Encoding UTF8
    Write-Host "-> MCP Config local actualizado (Suite Craft Completa): $mcpPath" -ForegroundColor Green
}

# Sincronizar plugin global (~/.gemini/config/plugins/craft-video-studio) y agentes globales si existe o si se solicita -SincronizarGlobal
$globalPluginDir = Join-Path $env:USERPROFILE ".gemini\config\plugins\craft-video-studio"
if ($SincronizarGlobal -or (Test-Path -LiteralPath $globalPluginDir)) {
    New-Item -ItemType Directory -Force -Path $globalPluginDir | Out-Null
    $pluginMcpPath = Join-Path $globalPluginDir "mcp_config.json"
    $pluginMcp = @{ mcpServers = (Build-CraftMcpMap -RootA $repoRoot -RootB $readB -UserRoot $userRoot) }
    $pluginMcp | ConvertTo-Json -Depth 6 | Set-Content -Path $pluginMcpPath -Encoding UTF8
    Write-Host "-> MCP Config global del plugin actualizado: $pluginMcpPath" -ForegroundColor Green

    $globalAgentsDir = Join-Path $env:USERPROFILE ".gemini\config\agents"
    $srcAgentsDir = Join-Path $repoRoot ".agents\agents"
    if (Test-Path -LiteralPath $srcAgentsDir) {
        New-Item -ItemType Directory -Force -Path $globalAgentsDir | Out-Null
        Get-ChildItem -LiteralPath $srcAgentsDir -Directory | ForEach-Object {
            $destAgentDir = Join-Path $globalAgentsDir $_.Name
            New-Item -ItemType Directory -Force -Path $destAgentDir | Out-Null
            Copy-Item -Path (Join-Path $_.FullName "*") -Destination $destAgentDir -Recurse -Force
        }
        Write-Host "-> Subagentes globales sincronizados desde .agents\agents a $globalAgentsDir" -ForegroundColor Green
    }

    $pluginSkillsDir = Join-Path $globalPluginDir "skills"
    $srcSkillsDir = Join-Path $repoRoot ".agents\skills"
    if (Test-Path -LiteralPath $srcSkillsDir) {
        New-Item -ItemType Directory -Force -Path $pluginSkillsDir | Out-Null
        Get-ChildItem -LiteralPath $srcSkillsDir -Directory | ForEach-Object {
            $destSkillDir = Join-Path $pluginSkillsDir $_.Name
            New-Item -ItemType Directory -Force -Path $destSkillDir | Out-Null
            Copy-Item -Path (Join-Path $_.FullName "*") -Destination $destSkillDir -Recurse -Force
        }
        Write-Host "-> Skills del proyecto sincronizados al plugin global: $pluginSkillsDir" -ForegroundColor Green
    }
}

Write-Host "`nEntorno y servidores MCP configurados correctamente." -ForegroundColor Cyan
Write-Host "==========================================================" -ForegroundColor Cyan
