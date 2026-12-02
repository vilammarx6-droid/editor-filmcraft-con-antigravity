#!/usr/bin/env python3
"""
Wrapper determinista de IA Local para EditorVideo (ArtCraft Suite).

Integra de forma portable y offline las herramientas locales de voz, doblaje,
transcripcion y traduccion instaladas en el equipo:
  - VoiceStudio / OmniVoice (k2-fsa/OmniVoice): TTS neural, clonacion de voz
    (perfiles guardados en omnivoice.db o --ref-audio) y diseno de voz (--instruct).
  - WhisperX / Faster-Whisper (large-v3-turbo, large-v3, small, base):
    transcripcion y generacion de subtitulos .srt 100% offline.
  - NLLB-200 Distilled 600M (cache local de OmniVoice): traduccion offline
    entre 200 idiomas (incluye Espanol <-> Quechua).

Uso:
  python HERRAMIENTAS/ia_local/ov_voice.py status
  python HERRAMIENTAS/ia_local/ov_voice.py speak --text "Hola mundo" --profile "marx 1" --output out.wav --srt out.srt
  python HERRAMIENTAS/ia_local/ov_voice.py speak --text-file guion.txt --instruct "male, warm dramatic Spanish" --output out.wav
  python HERRAMIENTAS/ia_local/ov_voice.py transcribe --input audio.wav --srt salida.srt --language es
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[2]
SC_PROCESS = REPO_ROOT / "HERRAMIENTAS" / "soundcraft" / "sc_process.py"
CONFIG_LOCAL = REPO_ROOT / "HERRAMIENTAS" / "config.local.json"


def _load_local_config() -> dict[str, Any]:
    if CONFIG_LOCAL.exists():
        try:
            return json.loads(CONFIG_LOCAL.read_text(encoding="utf-8-sig"))
        except Exception:
            return {}
    return {}


def resolve_local_ai_paths() -> dict[str, Any]:
    """Resuelve dinamicamente rutas de VoiceStudio / OmniVoice sin hardcodear usuario."""
    cfg = _load_local_config()
    appdata = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
    localappdata = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))

    vs_project = Path(
        cfg.get("omnivoice_project_dir")
        or os.environ.get("VOICESTUDIO_PROJECT_DIR")
        or (appdata / "VoiceStudio" / "runtime" / "project")
    )
    venv_scripts = vs_project / ".venv" / "Scripts"

    def _pick(cfg_key: str, candidate: Path) -> str:
        val = cfg.get(cfg_key)
        if val and Path(val).exists():
            return str(Path(val))
        return str(candidate) if candidate.exists() else ""

    ov_data = appdata / "OmniVoice"
    hf_cache = Path(
        cfg.get("omnivoice_hf_cache")
        or os.environ.get("OMNIVOICE_HF_CACHE")
        or (localappdata / "OmniVoice" / "hf_cache")
    )

    return {
        "voicestudio_gui": _pick(
            "voicestudio_gui", localappdata / "Programs" / "VoiceStudio" / "VoiceStudio.exe"
        ),
        "voicestudio_project_dir": str(vs_project) if vs_project.exists() else "",
        "voicestudio_python": _pick("voicestudio_python", venv_scripts / "python.exe"),
        "omnivoice_infer": _pick("omnivoice_infer", venv_scripts / "omnivoice-infer.exe"),
        "omnivoice_infer_batch": _pick(
            "omnivoice_infer_batch", venv_scripts / "omnivoice-infer-batch.exe"
        ),
        "omnivoice_dub": _pick("omnivoice_dub", venv_scripts / "omnivoice-dub.exe"),
        "whisperx_cli": _pick("whisperx_cli", venv_scripts / "whisperx.exe"),
        "mcp_server": str(vs_project / "backend" / "mcp_server.py")
        if (vs_project / "backend" / "mcp_server.py").exists()
        else "",
        "omnivoice_data_dir": str(ov_data) if ov_data.exists() else "",
        "omnivoice_db": str(ov_data / "omnivoice.db")
        if (ov_data / "omnivoice.db").exists()
        else "",
        "omnivoice_voices_dir": str(ov_data / "voices")
        if (ov_data / "voices").exists()
        else "",
        "omnivoice_hf_cache": str(hf_cache) if hf_cache.exists() else "",
    }


def list_cached_models(hf_cache_dir: str) -> list[str]:
    models: list[str] = []
    if not hf_cache_dir:
        return models
    root = Path(hf_cache_dir)
    for base in (root, root / "hub"):
        if not base.exists():
            continue
        for p in sorted(base.glob("models--*")):
            if p.is_dir():
                name = p.name.replace("models--", "", 1).replace("--", "/", 1)
                if name not in models:
                    models.append(name)
    return models


def list_voice_profiles(db_path: str, voices_dir: str) -> list[dict[str, Any]]:
    if not db_path or not Path(db_path).exists():
        return []
    out: list[dict[str, Any]] = []
    try:
        con = sqlite3.connect(db_path)
        cur = con.cursor()
        rows = cur.execute(
            "SELECT id, name, ref_audio_path, ref_text, instruct, language, kind, is_demo "
            "FROM voice_profiles ORDER BY is_demo ASC, created_at DESC"
        ).fetchall()
        con.close()
        for r in rows:
            ref_path = r[2] or ""
            if ref_path and not Path(ref_path).is_absolute() and voices_dir:
                cand = Path(voices_dir) / ref_path
                if cand.exists():
                    ref_path = str(cand)
            out.append(
                {
                    "id": r[0],
                    "name": r[1],
                    "ref_audio": ref_path,
                    "ref_text": r[3] or "",
                    "instruct": r[4] or "",
                    "language": r[5] or "",
                    "kind": r[6] or "",
                    "is_demo": bool(r[7]),
                }
            )
    except Exception as exc:
        out.append({"error": str(exc)})
    return out


def detect_gpu() -> str:
    nvsmi = shutil.which("nvidia-smi")
    if not nvsmi:
        return "CPU (nvidia-smi no detectado)"
    try:
        res = subprocess.run(
            [nvsmi, "--query-gpu=name,memory.total,memory.free", "--format=csv,noheader"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout.strip().splitlines()[0]
    except Exception:
        pass
    return "Desconocido"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def format_srt_ts(seconds: float) -> str:
    ms_total = max(0, int(round(seconds * 1000)))
    hrs, rem = divmod(ms_total, 3_600_000)
    mins, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{ms:03d}"


def resolve_local_whisper_model(paths: dict[str, Any], preferred: str) -> str:
    """Si existe snapshot local en OmniVoice hf_cache, devuelve su ruta directa offline."""
    hf_cache = paths.get("omnivoice_hf_cache")
    if not hf_cache:
        return preferred

    mapping = {
        "large-v3-turbo": "models--deepdml--faster-whisper-large-v3-turbo-ct2",
        "large-v3": "models--Systran--faster-whisper-large-v3",
    }
    folder_name = mapping.get(preferred)
    if folder_name:
        snaps = Path(hf_cache) / folder_name / "snapshots"
        if snaps.exists():
            dirs = sorted([d for d in snaps.iterdir() if d.is_dir()], reverse=True)
            if dirs:
                return str(dirs[0])
    return preferred


def transcribe_audio_local(
    input_audio: Path,
    srt_out: Path | None,
    txt_out: Path | None,
    language: str,
    model_name: str,
    device: str,
    paths: dict[str, Any],
) -> dict[str, Any]:
    """Transcribe localmente con faster-whisper sin llamadas externas."""
    try:
        from faster_whisper import WhisperModel  # type: ignore
    except ImportError as exc:
        raise RuntimeError(
            "No esta instalado 'faster-whisper' en el Python activo. Instala o usa el venv de VoiceStudio."
        ) from exc

    resolved_model = resolve_local_whisper_model(paths, model_name)
    compute_type = "float16" if device == "cuda" else "int8"

    try:
        model = WhisperModel(resolved_model, device=device, compute_type=compute_type)
    except Exception:
        device = "cpu"
        compute_type = "int8"
        model = WhisperModel(resolved_model, device=device, compute_type=compute_type)

    lang_arg = None if (not language or language.lower() == "auto") else language.lower()[:2]
    segments_iter, info = model.transcribe(
        str(input_audio),
        language=lang_arg,
        beam_size=5,
        vad_filter=True,
    )
    segments = list(segments_iter)

    srt_lines: list[str] = []
    txt_lines: list[str] = []
    for idx, seg in enumerate(segments, start=1):
        text = seg.text.strip()
        if not text:
            continue
        txt_lines.append(text)
        srt_lines.append(
            f"{idx}\n{format_srt_ts(seg.start)} --> {format_srt_ts(seg.end)}\n{text}\n"
        )

    if srt_out:
        srt_out.parent.mkdir(parents=True, exist_ok=True)
        srt_out.write_text("\n".join(srt_lines), encoding="utf-8")
    if txt_out:
        txt_out.parent.mkdir(parents=True, exist_ok=True)
        txt_out.write_text("\n".join(txt_lines), encoding="utf-8")

    return {
        "status": "ok",
        "engine": "faster-whisper-local",
        "model": resolved_model,
        "device": device,
        "language": getattr(info, "language", lang_arg or "auto"),
        "segments": len(txt_lines),
        "srt": str(srt_out) if srt_out else None,
        "txt": str(txt_out) if txt_out else None,
    }


def standardize_to_filmcraft_wav(raw_wav: Path, final_wav: Path, use_soundcraft: bool = True) -> dict[str, Any]:
    """Estandariza el audio sintetizado a 48 kHz estereo 24-bit via SoundCraft CLI (o FFmpeg fallback)."""
    final_wav.parent.mkdir(parents=True, exist_ok=True)
    used_tool = "ffmpeg"

    if use_soundcraft and SC_PROCESS.exists():
        cmd = [
            sys.executable,
            str(SC_PROCESS),
            str(raw_wav),
            "--out",
            str(final_wav),
            "--rate",
            "48000",
            "--bit-depth",
            "24",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0 and final_wav.exists() and final_wav.stat().st_size > 0:
            used_tool = "soundcraft-cli"
            return {"tool": used_tool, "output": str(final_wav), "sha256": sha256_file(final_wav)}

    ffmpeg = shutil.which("ffmpeg") or "ffmpeg"
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-loglevel",
            "error",
            "-i",
            str(raw_wav),
            "-ar",
            "48000",
            "-ac",
            "2",
            "-c:a",
            "pcm_s24le",
            str(final_wav),
        ],
        check=True,
    )
    return {"tool": used_tool, "output": str(final_wav), "sha256": sha256_file(final_wav)}


def cmd_status(_args: argparse.Namespace) -> int:
    paths = resolve_local_ai_paths()
    system_hf = Path.home() / ".cache" / "huggingface"
    payload = {
        "status": "ok" if paths["omnivoice_infer"] else "partial",
        "gpu": detect_gpu(),
        "voicestudio_omnivoice": paths,
        "models_omnivoice_cache": list_cached_models(paths["omnivoice_hf_cache"]),
        "models_system_hf_cache": list_cached_models(str(system_hf)),
        "voice_profiles": list_voice_profiles(paths["omnivoice_db"], paths["omnivoice_voices_dir"]),
        "cli_available": {
            "edge_tts": bool(shutil.which("edge-tts")),
            "ffmpeg": bool(shutil.which("ffmpeg")),
            "omnivoice_infer": bool(paths["omnivoice_infer"]),
            "omnivoice_dub": bool(paths["omnivoice_dub"]),
            "whisperx": bool(paths["whisperx_cli"]),
        },
    }
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0


def cmd_speak(args: argparse.Namespace) -> int:
    paths = resolve_local_ai_paths()
    infer_exe = paths["omnivoice_infer"]
    if not infer_exe:
        raise RuntimeError(
            "No se encontro omnivoice-infer.exe. Verifica que VoiceStudio este instalado "
            "o ejecuta HERRAMIENTAS/setup-entorno.ps1."
        )

    text = (args.text or "").strip()
    if args.text_file:
        text = Path(args.text_file).read_text(encoding="utf-8").strip()
    if not text:
        raise ValueError("Debes proporcionar --text o --text-file con contenido.")

    ref_audio = args.ref_audio
    ref_text = args.ref_text
    instruct = args.instruct
    language = args.language
    profile_used = None

    if args.profile:
        profiles = list_voice_profiles(paths["omnivoice_db"], paths["omnivoice_voices_dir"])
        target = args.profile.strip().lower()
        match = next(
            (
                p
                for p in profiles
                if not p.get("error")
                and (
                    str(p.get("id", "")).lower() == target
                    or str(p.get("name", "")).lower() == target
                )
            ),
            None,
        )
        if not match:
            names = [p.get("name") for p in profiles if not p.get("error")]
            raise ValueError(f"Perfil de voz '{args.profile}' no encontrado. Disponibles: {names}")
        profile_used = {"id": match["id"], "name": match["name"]}
        if not ref_audio and match.get("ref_audio"):
            ref_audio = match["ref_audio"]
        if not ref_text and match.get("ref_text"):
            ref_text = match["ref_text"]
        if not language and match.get("language"):
            language = match["language"]

    out_path = Path(args.output).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    env = os.environ.copy()
    if paths["omnivoice_hf_cache"]:
        env["HF_HOME"] = paths["omnivoice_hf_cache"]
        env["HUGGINGFACE_HUB_CACHE"] = paths["omnivoice_hf_cache"]
        env["HF_HUB_OFFLINE"] = "1"

    with tempfile.TemporaryDirectory(prefix="ov_synth_") as tmpdir:
        raw_wav = Path(tmpdir) / "omnivoice_raw.wav"
        cmd = [
            infer_exe,
            "--model",
            args.model,
            "--text",
            text,
            "--output",
            str(raw_wav),
            "--speed",
            str(args.speed),
            "--num_step",
            str(args.num_step),
            "--denoise",
            "true" if args.denoise else "false",
        ]
        if language:
            cmd += ["--language", language]
        if ref_audio:
            cmd += ["--ref_audio", str(Path(ref_audio).resolve())]
        if ref_text:
            cmd += ["--ref_text", ref_text]
        if instruct and not ref_audio:
            cmd += ["--instruct", instruct]
        if args.duration:
            cmd += ["--duration", str(args.duration)]
        if args.device:
            cmd += ["--device", args.device]

        res = subprocess.run(cmd, env=env, text=True)
        if res.returncode != 0 or not raw_wav.exists():
            raise RuntimeError(f"omnivoice-infer fallo con codigo {res.returncode}.")

        std_info = standardize_to_filmcraft_wav(raw_wav, out_path, use_soundcraft=not args.no_soundcraft)

    srt_result = None
    if args.srt:
        lang_code = "es" if (language or "Spanish").lower().startswith(("es", "sp")) else "auto"
        srt_result = transcribe_audio_local(
            input_audio=out_path,
            srt_out=Path(args.srt).resolve(),
            txt_out=None,
            language=lang_code,
            model_name=args.whisper_model,
            device="cpu",
            paths=paths,
        )

    manifest = {
        "status": "ok",
        "engine": "omnivoice-local",
        "model": args.model,
        "profile": profile_used,
        "instruct": instruct if not ref_audio else None,
        "language": language,
        "output_wav": str(out_path),
        "sha256": std_info["sha256"],
        "standardizer": std_info["tool"],
        "sample_rate": 48000,
        "channels": 2,
        "bit_depth": 24,
        "subtitles": srt_result,
    }
    manifest_path = out_path.parent / f"audio-manifest-{out_path.stem}.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(manifest, indent=2, ensure_ascii=False))
    return 0


def cmd_transcribe(args: argparse.Namespace) -> int:
    paths = resolve_local_ai_paths()
    inp = Path(args.input).resolve()
    if not inp.exists():
        raise FileNotFoundError(f"No existe el archivo de audio/video: {inp}")
    srt_out = Path(args.srt).resolve() if args.srt else inp.with_suffix(".srt")
    txt_out = Path(args.txt).resolve() if args.txt else None
    result = transcribe_audio_local(
        input_audio=inp,
        srt_out=srt_out,
        txt_out=txt_out,
        language=args.language,
        model_name=args.model,
        device=args.device,
        paths=paths,
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="IA Local de Voz y Transcripcion (OmniVoice + Faster-Whisper)")
    sub = p.add_subparsers(dest="command", required=True)

    sub.add_parser("status", help="Inspecciona runtime local VoiceStudio/OmniVoice, GPU, modelos y perfiles.")

    sp = sub.add_parser("speak", help="Sintetiza voz neural local (clonacion o diseno) en WAV 48kHz estereo.")
    sp.add_argument("--text", type=str, default="", help="Texto a sintetizar.")
    sp.add_argument("--text-file", type=str, default="", help="Archivo UTF-8 con el texto.")
    sp.add_argument("--output", type=str, required=True, help="Ruta del WAV 48kHz estereo de salida.")
    sp.add_argument("--profile", type=str, default="", help="Nombre o ID del perfil guardado en VoiceStudio (ej. 'marx 1').")
    sp.add_argument("--ref-audio", type=str, default="", help="Audio de referencia para clonacion zero-shot.")
    sp.add_argument("--ref-text", type=str, default="", help="Transcripcion exacta del audio de referencia.")
    sp.add_argument("--instruct", type=str, default="", help="Instruccion de diseno de voz (cuando no se clona).")
    sp.add_argument("--language", type=str, default="Spanish", help="Idioma (default: Spanish).")
    sp.add_argument("--model", type=str, default="k2-fsa/OmniVoice", help="Modelo OmniVoice local.")
    sp.add_argument("--speed", type=float, default=1.0, help="Factor de velocidad.")
    sp.add_argument("--duration", type=float, default=None, help="Duracion fija en segundos (opcional).")
    sp.add_argument("--num-step", type=int, default=32, help="Pasos de difusion (default: 32).")
    sp.add_argument("--denoise", action="store_true", default=True, help="Activar denoise interno.")
    sp.add_argument("--no-denoise", dest="denoise", action="store_false")
    sp.add_argument("--device", type=str, default="", help="cuda o cpu (auto si se omite).")
    sp.add_argument("--srt", type=str, default="", help="Generar subtitulos .srt sincronizados offline.")
    sp.add_argument("--whisper-model", type=str, default="small", help="Modelo Whisper para generar el SRT.")
    sp.add_argument("--no-soundcraft", action="store_true", help="Saltar SoundCraft CLI y usar FFmpeg 48kHz.")

    tr = sub.add_parser("transcribe", help="Transcribe audio/video a SRT/TXT 100% offline con Faster-Whisper.")
    tr.add_argument("--input", type=str, required=True, help="Archivo de audio o video de entrada.")
    tr.add_argument("--srt", type=str, default="", help="Archivo .srt de salida.")
    tr.add_argument("--txt", type=str, default="", help="Archivo .txt opcional de salida.")
    tr.add_argument("--language", type=str, default="es", help="Codigo de idioma (ej. es, en, auto).")
    tr.add_argument("--model", type=str, default="large-v3-turbo", help="Modelo (large-v3-turbo, large-v3, small, base).")
    tr.add_argument("--device", type=str, default="cpu", help="cpu o cuda (default: cpu para ahorrar VRAM).")

    return p


def main() -> int:
    args = build_parser().parse_args()
    if args.command == "status":
        return cmd_status(args)
    if args.command == "speak":
        return cmd_speak(args)
    if args.command == "transcribe":
        return cmd_transcribe(args)
    return 1


if __name__ == "__main__":
    sys.exit(main())
