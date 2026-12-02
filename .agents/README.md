# Arquitectura de Agentes, Skills y MCP (`.agents/`)

Esta carpeta concentra toda la capa cognitiva y operativa de **EditorVideo** organizada en 3 bloques claros:

```text
.agents/
├── README.md                  # Este índice maestro
├── mcp_config.template.json   # Plantilla portable de servidores MCP (11 apps ArtCraft)
├── mcp_config.json            # (Local, gitignored) Generado por HERRAMIENTAS/setup-entorno.ps1
├── roles/                     # 1. Manuales de roles numerados (01..08)
│   ├── 01_director.md         # Orquestación general y despacho híbrido
│   ├── 02_guionista.md        # Guion, hooks 0-3s, Fórmula Viral v2 y PdfCraft
│   ├── 03_sonidista.md        # OmniVoice IA local, Edge-TTS, Lyria 3.5, Sidechain gated y SoundCraft
│   ├── 04_disenador_visual.md # VectorCraft, AniCraft, EffectCraft, Cards, LightCraft y Remotion
│   ├── 05_montajista.md       # Montaje nativo FilmCraft (.fcproj), Modo A + Bridge :8765
│   ├── 06_auditor_qa.md       # Auditoría visual 2x2, safe zones y Quality Gate EBU R128
│   ├── 07_disenador_miniaturas.md # Portadas de alto CTR en PhotoCraft CLI
│   └── 08_cirujano_revisiones.md  # Parches quirúrgicos no destructivos sobre .fcproj
├── agents/                    # 2. Subagentes persistentes de Antigravity (sincronizados a ~/.gemini/config/agents/)
│   ├── guionista-filmcraft/agent.md
│   ├── sonidista-filmcraft/agent.md
│   ├── disenador-filmcraft/agent.md
│   ├── montajista-filmcraft/agent.md
│   ├── disenador-miniaturas/agent.md
│   ├── auditor-filmcraft/agent.md
│   └── cirujano-filmcraft/agent.md
└── skills/                    # 3. Skills deterministas on-demand (sincronizados al plugin global craft-video-studio)
    ├── craft-video-workflow/SKILL.md  # Flujo maestro cross-workspace punta a punta
    ├── craft-suite-design/SKILL.md    # Catálogo y matriz de las 11 apps ArtCraft
    ├── craft-audio/SKILL.md           # Audio 48kHz, BSO moderna Lyria 3.5, IA local OmniVoice y transcriptor
    ├── craft-remotion/SKILL.md        # Subtítulos kinéticos e infografías ProRes 4444 RGBA
    ├── craft-thumbnails/SKILL.md      # Miniaturas deterministas en PhotoCraft CLI
    └── craft-quality-gate/SKILL.md    # EBU R128, collage 2x2 y manifiestos SHA-256
```

## Sincronización Global con Antigravity
Ejecuta desde la raíz del repositorio para actualizar `config.local.json`, `mcp_config.json`, los subagentes globales (`~/.gemini/config/agents/`) y el plugin global (`~/.gemini/config/plugins/craft-video-studio/`):

```powershell
powershell -ExecutionPolicy Bypass -File .\HERRAMIENTAS\setup-entorno.ps1 -SincronizarGlobal
```
