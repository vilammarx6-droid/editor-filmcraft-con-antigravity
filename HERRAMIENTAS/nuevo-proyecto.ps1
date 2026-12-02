param(
  [Parameter(Mandatory=$true)]
  [string]$Nombre,

  [ValidateSet("vertical_1080","horizontal_1080","cuadrado_1080","cine_1080_24","vertical_720","horizontal_720","vertical_480","horizontal_480","vertical_420","horizontal_420")]
  [string]$Formato = "vertical_720",

  [switch]$UsarBandeja
)

$ErrorActionPreference = "Stop"

# Rutas dinámicas portables
$Root = (Resolve-Path "$PSScriptRoot\..").Path

# Obtener binario de FilmCraft desde config.local.json o búsqueda dinámica
$configFile = Join-Path $PSScriptRoot "config.local.json"
$Cli = ""
if (Test-Path $configFile) {
    try {
        $cfg = Get-Content $configFile -Raw | ConvertFrom-Json
        if ($cfg.filmcraft_cli -and (Test-Path $cfg.filmcraft_cli)) {
            $Cli = $cfg.filmcraft_cli
        }
    } catch {}
}

if (-not $Cli -or -not (Test-Path $Cli)) {
    if ($env:FILMCRAFT_HOME -and (Test-Path (Join-Path $env:FILMCRAFT_HOME "filmcraft-cli.exe"))) {
        $Cli = Join-Path $env:FILMCRAFT_HOME "filmcraft-cli.exe"
    } else {
        $fcRoot = Join-Path $env:USERPROFILE ".gemini\antigravity\scratch\craft_tools\filmcraft"
        if (Test-Path $fcRoot) {
            $cand = Get-ChildItem -Path $fcRoot -Filter "filmcraft-cli.exe" -Recurse -ErrorAction SilentlyContinue |
                Sort-Object { if ($_.Directory.Name -match '(\d+)\.(\d+)\.(\d+)') { ([int]$matches[1]*1000000)+([int]$matches[2]*1000)+[int]$matches[3] } else { 0 } } -Descending |
                Select-Object -First 1
            if ($cand) { $Cli = $cand.FullName }
        }
    }
}

$Formatos = @{
  "vertical_1080"   = @{ W = 1080; H = 1920; FPS = 30; Nombre = "Vertical 1080p" }
  "horizontal_1080" = @{ W = 1920; H = 1080; FPS = 30; Nombre = "Horizontal 1080p" }
  "cuadrado_1080"   = @{ W = 1080; H = 1080; FPS = 30; Nombre = "Cuadrado 1080p" }
  "cine_1080_24"    = @{ W = 1920; H = 1080; FPS = 24; Nombre = "Cine 1080p 24fps" }
  "vertical_720"    = @{ W = 720;  H = 1280; FPS = 30; Nombre = "Vertical 720p" }
  "horizontal_720"  = @{ W = 1280; H = 720;  FPS = 30; Nombre = "Horizontal 720p" }
  "vertical_480"    = @{ W = 480;  H = 854;  FPS = 30; Nombre = "Vertical 480p" }
  "horizontal_480"  = @{ W = 854;  H = 480;  FPS = 30; Nombre = "Horizontal 480p" }
  "vertical_420"    = @{ W = 420;  H = 746;  FPS = 30; Nombre = "Vertical 420p" }
  "horizontal_420"  = @{ W = 746;  H = 420;  FPS = 30; Nombre = "Horizontal 420p" }
}

$Fecha = Get-Date -Format "yyyy-MM-dd"
$Slug = $Nombre.Normalize([Text.NormalizationForm]::FormD)
$Slug = -join ($Slug.ToCharArray() | Where-Object { [Globalization.CharUnicodeInfo]::GetUnicodeCategory($_) -ne [Globalization.UnicodeCategory]::NonSpacingMark })
$Slug = $Slug.ToLower() -replace "[^a-z0-9]+", "-"
$Slug = $Slug.Trim("-")
if ([string]::IsNullOrWhiteSpace($Slug)) { throw "Nombre invalido." }

$Proyecto = Join-Path $Root "PROYECTOS\$Fecha`_$Slug"
if (Test-Path $Proyecto) { throw "Ya existe: $Proyecto" }

$Subcarpetas = @(
  "00_brief",
  "00_brief\referencia",
  "01_fuentes\video",
  "01_fuentes\audio",
  "01_fuentes\musica",
  "01_fuentes\graficos",
  "01_fuentes\referencias",
  "02_filmcraft",
  "03_exports",
  "04_previews",
  "05_logs"
)

foreach ($sub in $Subcarpetas) {
  New-Item -ItemType Directory -Path (Join-Path $Proyecto $sub) -Force | Out-Null
}

# Ingesta opcional desde ESTUDIO_3_CARPETAS (01_VIDEOS_ENTRADA + 02_VIDEOS_REFERENCIA)
if ($UsarBandeja) {
  $bandejaEntrada = Join-Path $Root "ESTUDIO_3_CARPETAS\01_VIDEOS_ENTRADA"
  $bandejaRef     = Join-Path $Root "ESTUDIO_3_CARPETAS\02_VIDEOS_REFERENCIA"

  if (Test-Path -LiteralPath $bandejaEntrada) {
    $entradaFiles = Get-ChildItem -LiteralPath $bandejaEntrada -File | Where-Object { $_.Name -ne ".gitkeep" -and $_.Extension -ne ".md" }
    foreach ($ef in $entradaFiles) {
      $destSub = if ($ef.Extension.ToLower() -in @(".wav",".mp3",".m4a",".aac",".ogg",".flac")) { "01_fuentes\audio" } else { "01_fuentes\video" }
      Copy-Item -LiteralPath $ef.FullName -Destination (Join-Path $Proyecto $destSub) -Force
    }
    if ($entradaFiles.Count -gt 0) {
      Write-Host "-> Ingestados $($entradaFiles.Count) archivo(s) desde ESTUDIO_3_CARPETAS\01_VIDEOS_ENTRADA" -ForegroundColor Cyan
    }
  }

  if (Test-Path -LiteralPath $bandejaRef) {
    $refExts = @(".mp4",".mov",".mkv",".webm",".avi",".m4v",".txt",".md",".srt",".vtt",".json",".csv",".pdf",".png",".jpg",".jpeg",".webp")
    $refFiles = Get-ChildItem -LiteralPath $bandejaRef -File | Where-Object { $_.Name -ne ".gitkeep" -and $_.Name.ToLower() -ne "readme.md" -and ($_.Extension.ToLower() -in $refExts) }
    foreach ($rf in $refFiles) {
      Copy-Item -LiteralPath $rf.FullName -Destination (Join-Path $Proyecto "01_fuentes\referencias") -Force
    }
    if ($refFiles.Count -gt 0) {
      Write-Host "-> Ingestados $($refFiles.Count) archivo(s) de referencia (videos/textos/PDF/imagenes) desde ESTUDIO_3_CARPETAS\02_VIDEOS_REFERENCIA" -ForegroundColor Cyan
      $analizador = Join-Path $PSScriptRoot "analizar-referencia.py"
      if (Test-Path -LiteralPath $analizador) {
        Write-Host "-> Analizando referencias automaticamente..." -ForegroundColor Yellow
        & python $analizador --input (Join-Path $Proyecto "01_fuentes\referencias") --out-dir (Join-Path $Proyecto "00_brief\referencia")
      }
    }
  }
}

$f = $Formatos[$Formato]
$plantillaBrief = Join-Path $Root "_PLANTILLA\brief.md"
if (Test-Path $plantillaBrief) {
    $brief = Get-Content $plantillaBrief -Raw -Encoding UTF8
    $brief = $brief.Replace("{{NOMBRE}}", $Nombre)
    $brief = $brief.Replace("{{FECHA}}", $Fecha)
    $brief = $brief.Replace("{{FORMATO}}", $Formato)
    $brief = $brief.Replace("{{RESOLUCION}}", "$($f.W)x$($f.H)")
} else {
    $brief = "# Brief - $Nombre`n`n- Fecha: $Fecha`n- Formato: $Formato ($($f.W)x$($f.H))`n`n## Guion`n(Escribe aqui el guion para locucion)"
}
Set-Content -Path (Join-Path $Proyecto "00_brief\brief.md") -Value $brief -Encoding UTF8

$log = "# Edit log - $Nombre`n`n- $Fecha - Proyecto creado ($Formato, $($f.W)x$($f.H))."
Set-Content -Path (Join-Path $Proyecto "05_logs\edit-log.md") -Value $log -Encoding UTF8

$Fcproj = Join-Path $Proyecto "02_filmcraft\$Slug`_v01.fcproj"
if ($Cli -and (Test-Path $Cli)) {
  & $Cli --save-as $Fcproj exec file.newProject name=$Slug | Out-Null
  if ($LASTEXITCODE -ne 0 -or -not (Test-Path $Fcproj)) {
    throw "FilmCraft no pudo crear el proyecto: $Fcproj"
  }
  & $Cli --project $Fcproj --save exec file.newSequence name="Principal" width=$($f.W) height=$($f.H) fps=$($f.FPS) | Out-Null
  if ($LASTEXITCODE -ne 0) {
    throw "FilmCraft no pudo crear la secuencia."
  }
} else {
  Write-Warning "No se encontro filmcraft-cli.exe. Ejecuta .\HERRAMIENTAS\setup-entorno.ps1 para configurarlo."
}

Write-Host ""
Write-Host "Proyecto creado exitosamente:" -ForegroundColor Green
Write-Host "  $Proyecto"
Write-Host ""
Write-Host "Brief:      $Proyecto\00_brief\brief.md"
Write-Host "FilmCraft:  $Fcproj"
Write-Host "Exportar a: $Proyecto\03_exports"
