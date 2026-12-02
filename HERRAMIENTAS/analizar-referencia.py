#!/usr/bin/env python3
"""
Analizador Determinista de Videos de Referencia para EditorVideo (Suite ArtCraft).

Estudia las referencias dentro de un proyecto (PROYECTOS/<slug>/01_fuentes/referencias) o una
ruta especifica (videos, textos .txt/.md/.srt, PDFs e imagenes) y extrae un perfil tecnico y
estilistico real para que el Guionista, Disenador Visual, Sonidista y Montajista repliquen el
estilo de edicion en FilmCraft:

  - Especificaciones reales (resolucion, aspecto 9:16 / 16:9 / 1:1, formato sugerido, FPS, duracion, audio).
  - Ritmo de edicion (deteccion real de cortes con ffmpeg scdet: ASL promedio, cortes/minuto, hook 0-5s).
  - Perfil de audio EBU R128 (LUFS integrado, True Peak dBTP, LRA rango dinamico).
  - Paleta de colores dominante (top 6 HEX extraidos de fotogramas o imagenes reales).
  - Hoja de contacto visual 3x3 (collage_referencia_<slug>.png) para inspeccion directa de tipografia,
    subtitulos, safe zones, encuadres y transiciones.
  - Lectura directa de textos/guiones (.txt/.md/.srt) y extraccion de PDFs (PdfCraft).
  - Opcional (--transcribir): transcripcion offline con Faster-Whisper (ov_voice.py) para analizar
    el gancho verbal (0-5s) y velocidad de locucion (palabras por minuto).

Uso:
  python HERRAMIENTAS/analizar-referencia.py --project "PROYECTOS/2026-12-02_mi-novela"
  python HERRAMIENTAS/analizar-referencia.py --project "PROYECTOS/2026-12-02_mi-novela" --transcribir
  python HERRAMIENTAS/analizar-referencia.py --input "mi_ref.mp4" --out-dir "salida/"
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[1]
OV_VOICE = REPO_ROOT / "HERRAMIENTAS" / "ia_local" / "ov_voice.py"
PF_EXTRACT = REPO_ROOT / "HERRAMIENTAS" / "pdfcraft" / "pf_extract.py"
VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v"}
TEXT_EXTS = {".txt", ".md", ".srt", ".vtt", ".json", ".csv"}
PDF_EXTS = {".pdf"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _safe_slug(name: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9_-]+", "_", name).strip("_")
    return s[:64] or "referencia"


def _run(cmd: list[str], timeout: int = 180) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)


def probe_video(video_path: Path) -> dict[str, Any]:
    ffprobe = shutil.which("ffprobe") or "ffprobe"
    res = _run([
        ffprobe, "-v", "error",
        "-show_format", "-show_streams",
        "-of", "json", str(video_path),
    ])
    if res.returncode != 0:
        raise RuntimeError(f"ffprobe fallo sobre {video_path}: {res.stderr.strip()}")
    data = json.loads(res.stdout)
    streams = data.get("streams", [])
    fmt = data.get("format", {})

    v = next((s for s in streams if s.get("codec_type") == "video"), None)
    a = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if not v:
        raise RuntimeError(f"No se encontro pista de video en {video_path}")

    w = int(v.get("width", 0))
    h = int(v.get("height", 0))
    dur = float(fmt.get("duration") or v.get("duration") or 0.0)
    fps_raw = v.get("r_frame_rate") or v.get("avg_frame_rate") or "30/1"
    try:
        num, den = fps_raw.split("/")
        fps = round(float(num) / max(float(den), 1.0), 2)
    except Exception:
        fps = 30.0

    ratio = w / max(h, 1)
    if ratio < 0.75:
        aspecto = "9:16"
        formato_sugerido = "vertical_1080" if h >= 1280 else "vertical_720"
    elif ratio > 1.3:
        aspecto = "16:9"
        formato_sugerido = "cine_1080_24" if fps <= 25 else "horizontal_1080"
    else:
        aspecto = "1:1"
        formato_sugerido = "cuadrado_1080"

    return {
        "width": w,
        "height": h,
        "aspect_ratio": aspecto,
        "formato_sugerido": formato_sugerido,
        "fps": fps,
        "duration_sec": round(dur, 2),
        "video_codec": v.get("codec_name", ""),
        "has_audio": a is not None,
        "audio_sample_rate": int(a.get("sample_rate", 0)) if a else 0,
        "audio_channels": int(a.get("channels", 0)) if a else 0,
    }


def detect_cuts(video_path: Path, duration_sec: float, threshold: float = 10.0) -> dict[str, Any]:
    """Detecta cambios de escena reales con ffmpeg scdet para medir el ritmo de edicion."""
    ffmpeg = shutil.which("ffmpeg") or "ffmpeg"
    # Limitar analisis de cortes a los primeros 180s si el video es muy largo para mantener rapidez
    cmd = [ffmpeg, "-hide_banner", "-v", "info"]
    if duration_sec > 180:
        cmd += ["-t", "180"]
    cmd += [
        "-i", str(video_path),
        "-vf", f"scdet=t={threshold}:s=1",
        "-an", "-f", "null", "-",
    ]
    res = _run(cmd, timeout=180)
    times: list[float] = []
    for line in res.stderr.splitlines():
        m = re.search(r"lavfi\.scd\.time:\s*([0-9]+(?:\.[0-9]+)?)", line)
        if m:
            t = round(float(m.group(1)), 2)
            if t > 0.25 and (not times or t - times[-1] >= 0.35):
                times.append(t)

    analyzed_dur = min(duration_sec, 180.0) if duration_sec > 0 else 1.0
    shot_count = len(times) + 1
    avg_shot = round(analyzed_dur / max(shot_count, 1), 2)
    cuts_per_min = round((len(times) / max(analyzed_dur, 1.0)) * 60.0, 1)

    if avg_shot < 1.8:
        pacing = "frenetico (TikTok/Shorts alto impacto, cortes cada <1.8s)"
    elif avg_shot < 3.5:
        pacing = "dinamico (redes modernas / storytelling agil, cortes cada 1.8-3.5s)"
    elif avg_shot < 6.5:
        pacing = "cinematografico (planos sostenidos dramaticos, 3.5-6.5s)"
    else:
        pacing = "pausado / plano secuencia (>6.5s por plano)"

    hook_cuts = [t for t in times if t <= 6.0]
    return {
        "analyzed_seconds": round(analyzed_dur, 2),
        "total_cuts": len(times),
        "estimated_shots": shot_count,
        "avg_shot_length_sec": avg_shot,
        "cuts_per_minute": cuts_per_min,
        "pacing_profile": pacing,
        "hook_cuts_0_to_6s": hook_cuts,
        "first_15_cuts_sec": times[:15],
    }


def analyze_audio_loudness(video_path: Path, has_audio: bool, duration_sec: float) -> dict[str, Any]:
    if not has_audio:
        return {"has_audio": False}
    ffmpeg = shutil.which("ffmpeg") or "ffmpeg"
    cmd = [ffmpeg, "-hide_banner", "-nostats"]
    if duration_sec > 180:
        cmd += ["-t", "180"]
    cmd += ["-i", str(video_path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"]
    res = _run(cmd, timeout=180)
    text = res.stderr

    def _find_last(pattern: str) -> float | None:
        matches = re.findall(pattern, text)
        return float(matches[-1]) if matches else None

    lufs = _find_last(r"I:\s*(-?[0-9]+(?:\.[0-9]+)?)\s*LUFS")
    lra = _find_last(r"LRA:\s*(-?[0-9]+(?:\.[0-9]+)?)\s*LU")
    tp = _find_last(r"Peak:\s*(-?[0-9]+(?:\.[0-9]+)?)\s*dBFS")
    return {
        "has_audio": True,
        "integrated_lufs": lufs,
        "loudness_range_lu": lra,
        "true_peak_dbtp": tp,
    }


def extract_collage_and_palette(
    video_path: Path,
    duration_sec: float,
    aspect_ratio: str,
    collage_out: Path,
) -> dict[str, Any]:
    """Extrae 9 fotogramas clave (incluyendo hook 0-4s), arma hoja 3x3 y calcula paleta HEX."""
    ffmpeg = shutil.which("ffmpeg") or "ffmpeg"
    dur = max(duration_sec, 1.0)
    # 9 instantes clave: 3 en el hook inicial + 6 a lo largo de la curva narrativa
    raw_points = [
        min(0.4, dur * 0.05),
        min(1.6, dur * 0.12),
        min(3.2, dur * 0.20),
        dur * 0.30,
        dur * 0.45,
        dur * 0.60,
        dur * 0.74,
        dur * 0.86,
        dur * 0.94,
    ]
    # Garantizar orden creciente y dentro de duracion
    points = [round(min(max(t, 0.05), max(dur - 0.1, 0.05)), 2) for t in raw_points]

    tile_w, tile_h = (360, 640) if aspect_ratio == "9:16" else ((480, 480) if aspect_ratio == "1:1" else (480, 270))
    collage_out.parent.mkdir(parents=True, exist_ok=True)
    palette_hex: list[str] = []

    with tempfile.TemporaryDirectory(prefix="ref_frames_") as tmp:
        tmp_dir = Path(tmp)
        frame_files: list[Path] = []
        for idx, ts in enumerate(points):
            out_f = tmp_dir / f"f_{idx:02d}.png"
            vf = (
                f"scale={tile_w}:{tile_h}:force_original_aspect_ratio=decrease,"
                f"pad={tile_w}:{tile_h}:(ow-iw)/2:(oh-ih)/2:color=black"
            )
            res = _run([
                ffmpeg, "-y", "-hide_banner", "-loglevel", "error",
                "-ss", str(ts), "-i", str(video_path),
                "-frames:v", "1", "-vf", vf, str(out_f),
            ], timeout=60)
            if res.returncode == 0 and out_f.exists():
                # Estampar etiqueta de tiempo si Pillow esta disponible (sin depender de fontconfig en ffmpeg)
                try:
                    from PIL import Image, ImageDraw  # type: ignore
                    im = Image.open(out_f).convert("RGB")
                    draw = ImageDraw.Draw(im)
                    draw.rectangle([6, 6, 128, 30], fill=(0, 0, 0))
                    draw.text((12, 12), f"#{idx+1} {ts:05.2f}s", fill=(250, 204, 21))
                    im.save(out_f)
                except Exception:
                    pass
                frame_files.append(out_f)

        if frame_files:
            # Rellenar hasta 9 si falto alguno
            while len(frame_files) < 9:
                frame_files.append(frame_files[-1])

            # Ensamblar cuadricula 3x3
            inputs: list[str] = []
            for ff in frame_files[:9]:
                inputs += ["-i", str(ff)]
            fc = (
                "[0:v][1:v][2:v]hstack=inputs=3[r0];"
                "[3:v][4:v][5:v]hstack=inputs=3[r1];"
                "[6:v][7:v][8:v]hstack=inputs=3[r2];"
                "[r0][r1][r2]vstack=inputs=3[out]"
            )
            _run([
                ffmpeg, "-y", "-hide_banner", "-loglevel", "error",
                *inputs, "-filter_complex", fc, "-map", "[out]",
                str(collage_out),
            ], timeout=60)

            # Extraer paleta dominante (5 colores HEX cuantizados via ffmpeg raw RGB)
            rgb_res = subprocess.run(
                [
                    ffmpeg, "-hide_banner", "-loglevel", "error",
                    "-i", str(collage_out),
                    "-vf", "scale=64:64", "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
                ],
                capture_output=True,
                timeout=30,
            )
            if rgb_res.returncode == 0 and rgb_res.stdout:
                raw = rgb_res.stdout
                bins: collections.Counter[tuple[int, int, int]] = collections.Counter()
                for i in range(0, len(raw) - 2, 3):
                    r, g, b = raw[i], raw[i + 1], raw[i + 2]
                    # Cuantizar en pasos de 24 para agrupar tonos dominantes
                    qr, qg, qb = (r // 24) * 24 + 12, (g // 24) * 24 + 12, (b // 24) * 24 + 12
                    qr, qg, qb = min(qr, 255), min(qg, 255), min(qb, 255)
                    bins[(qr, qg, qb)] += 1
                for (r, g, b), _ in bins.most_common(12):
                    hx = f"#{r:02X}{g:02X}{b:02X}"
                    if hx not in palette_hex:
                        palette_hex.append(hx)
                    if len(palette_hex) >= 6:
                        break

    return {
        "collage_path": str(collage_out) if collage_out.exists() else "",
        "sampled_timestamps_sec": points,
        "dominant_palette_hex": palette_hex,
    }


def optional_transcribe(video_path: Path, out_dir: Path, slug: str, language: str) -> dict[str, Any] | None:
    if not OV_VOICE.exists():
        return None
    srt_path = out_dir / f"transcripcion_ref_{slug}.srt"
    txt_path = out_dir / f"transcripcion_ref_{slug}.txt"
    res = _run([
        sys.executable, str(OV_VOICE), "transcribe",
        "--input", str(video_path),
        "--srt", str(srt_path),
        "--txt", str(txt_path),
        "--language", language,
        "--model", "small",
    ], timeout=300)
    if res.returncode != 0 or not txt_path.exists():
        return {"status": "skipped", "reason": res.stderr.strip()[:240]}
    txt = txt_path.read_text(encoding="utf-8", errors="replace").strip()
    words = len(txt.split())
    return {
        "status": "ok",
        "srt": str(srt_path),
        "txt": str(txt_path),
        "word_count": words,
        "opening_excerpt": " ".join(txt.split()[:35]),
    }


def analyze_single_video(
    video_path: Path,
    out_dir: Path,
    transcribe: bool,
    language: str,
    scene_threshold: float,
) -> dict[str, Any]:
    slug = _safe_slug(video_path.stem)
    tech = probe_video(video_path)
    cuts = detect_cuts(video_path, tech["duration_sec"], threshold=scene_threshold)
    audio = analyze_audio_loudness(video_path, tech["has_audio"], tech["duration_sec"])
    collage_out = out_dir / f"collage_referencia_{slug}.png"
    visual = extract_collage_and_palette(video_path, tech["duration_sec"], tech["aspect_ratio"], collage_out)
    transcript = optional_transcribe(video_path, out_dir, slug, language) if transcribe else None

    wpm = None
    if transcript and transcript.get("status") == "ok" and tech["duration_sec"] > 0:
        wpm = round((transcript["word_count"] / tech["duration_sec"]) * 60.0, 1)
        transcript["estimated_wpm"] = wpm

    return {
        "file": str(video_path),
        "filename": video_path.name,
        "sha256": _sha256(video_path),
        "technical": tech,
        "editing_rhythm": cuts,
        "audio_profile": audio,
        "visual_profile": visual,
        "transcript": transcript,
    }


def extract_image_palette(image_path: Path) -> list[str]:
    ffmpeg = shutil.which("ffmpeg") or "ffmpeg"
    palette_hex: list[str] = []
    rgb_res = subprocess.run(
        [
            ffmpeg, "-hide_banner", "-loglevel", "error",
            "-i", str(image_path),
            "-vf", "scale=64:64", "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
        ],
        capture_output=True,
        timeout=30,
    )
    if rgb_res.returncode == 0 and rgb_res.stdout:
        raw = rgb_res.stdout
        bins: collections.Counter[tuple[int, int, int]] = collections.Counter()
        for i in range(0, len(raw) - 2, 3):
            r, g, b = raw[i], raw[i + 1], raw[i + 2]
            qr, qg, qb = min((r // 24) * 24 + 12, 255), min((g // 24) * 24 + 12, 255), min((b // 24) * 24 + 12, 255)
            bins[(qr, qg, qb)] += 1
        for (r, g, b), _ in bins.most_common(12):
            hx = f"#{r:02X}{g:02X}{b:02X}"
            if hx not in palette_hex:
                palette_hex.append(hx)
            if len(palette_hex) >= 6:
                break
    return palette_hex


def analyze_text_reference(text_path: Path) -> dict[str, Any]:
    content = text_path.read_text(encoding="utf-8", errors="replace").strip()
    words = len(content.split())
    lines_cnt = len(content.splitlines())
    return {
        "kind": "text",
        "file": str(text_path),
        "filename": text_path.name,
        "sha256": _sha256(text_path),
        "word_count": words,
        "line_count": lines_cnt,
        "excerpt": content[:4000],
        "truncated": len(content) > 4000,
    }


def analyze_pdf_reference(pdf_path: Path, out_dir: Path) -> dict[str, Any]:
    slug = _safe_slug(pdf_path.stem)
    extracted_text = ""
    extractor = "none"

    if PF_EXTRACT.exists():
        pf_out = out_dir / f"pdf_ref_{slug}"
        res = _run([sys.executable, str(PF_EXTRACT), str(pdf_path), "--out", str(pf_out)], timeout=120)
        if res.returncode == 0:
            for cand in (pf_out / "texto_extraido.txt", pf_out / f"{pdf_path.stem}.txt"):
                if cand.exists():
                    extracted_text = cand.read_text(encoding="utf-8", errors="replace").strip()
                    extractor = "pdfcraft"
                    break
            if not extracted_text and pf_out.exists():
                txts = sorted(pf_out.glob("*.txt"))
                if txts:
                    extracted_text = txts[0].read_text(encoding="utf-8", errors="replace").strip()
                    extractor = "pdfcraft"

    if not extracted_text:
        try:
            from pypdf import PdfReader  # type: ignore
            reader = PdfReader(str(pdf_path))
            extracted_text = "\n\n".join((p.extract_text() or "") for p in reader.pages).strip()
            extractor = "pypdf"
        except Exception:
            pass

    return {
        "kind": "pdf",
        "file": str(pdf_path),
        "filename": pdf_path.name,
        "sha256": _sha256(pdf_path),
        "extractor": extractor,
        "word_count": len(extracted_text.split()) if extracted_text else 0,
        "excerpt": extracted_text[:4000],
        "truncated": len(extracted_text) > 4000,
    }


def analyze_image_reference(image_path: Path) -> dict[str, Any]:
    return {
        "kind": "image",
        "file": str(image_path),
        "filename": image_path.name,
        "sha256": _sha256(image_path),
        "dominant_palette_hex": extract_image_palette(image_path),
    }


def build_style_guide_md(
    video_results: list[dict[str, Any]],
    text_results: list[dict[str, Any]],
    pdf_results: list[dict[str, Any]],
    image_results: list[dict[str, Any]],
    out_dir: Path,
) -> str:
    total = len(video_results) + len(text_results) + len(pdf_results) + len(image_results)
    lines: list[str] = [
        "# Guía de Estilo y Referencias Aprendidas",
        "",
        f"- **Generado:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"- **Referencias analizadas:** `{total}` total (`{len(video_results)}` video(s), `{len(text_results)}` texto(s), `{len(pdf_results)}` PDF(s), `{len(image_results)}` imagen(es))",
        "- **Regla de uso para agentes:** Replicar **ritmo, encuadre, estética, tipografía, posición de subtítulos, tono narrativo y directrices** usando la Suite ArtCraft (`FilmCraft`, `SoundCraft`, `EffectCraft`, `VectorCraft`, `Remotion`, `PhotoCraft`), Google Flow / Flow Music e IA local (`OmniVoice`). **Nunca** copiar contenido protegido ajeno.",
        "",
    ]

    for idx, item in enumerate(text_results, 1):
        lines += [
            f"## Referencia de Texto {idx}: `{item['filename']}`",
            f"- **Palabras:** `{item['word_count']}` | **Líneas:** `{item['line_count']}` | **Ruta:** `{item['file']}`",
            "",
            "```text",
            item["excerpt"],
            "```",
            "",
        ]
        if item.get("truncated"):
            lines.append(f"*(Extracto truncado a 4000 caracteres; leer archivo completo en `{item['file']}`)*\n")

    for idx, item in enumerate(pdf_results, 1):
        lines += [
            f"## Referencia PDF {idx}: `{item['filename']}`",
            f"- **Extractor:** `{item['extractor']}` | **Palabras:** `{item['word_count']}` | **Ruta:** `{item['file']}`",
            "",
        ]
        if item["excerpt"]:
            lines += ["```text", item["excerpt"], "```", ""]
        else:
            lines.append("*(No se pudo extraer texto plano; inspeccionar con `pdfcraft` MCP)*\n")

    for idx, item in enumerate(image_results, 1):
        lines += [
            f"## Referencia Visual (Imagen) {idx}: `{item['filename']}`",
            f"- **Ruta (inspeccionar con `read_file`):** `{item['file']}`",
            f"- **Paleta HEX aproximada:** `{', '.join(item.get('dominant_palette_hex', []))}`",
            "",
        ]

    for idx, item in enumerate(video_results, 1):
        t = item["technical"]
        r = item["editing_rhythm"]
        a = item["audio_profile"]
        v = item["visual_profile"]
        tr = item.get("transcript")

        lines += [
            f"## Referencia de Video {idx}: `{item['filename']}`",
            "",
            "### 1. Formato y Especificaciones",
            f"- **Resolución / Aspecto:** `{t['width']}x{t['height']}` (`{t['aspect_ratio']}`) → Formato FilmCraft sugerido: **`{t['formato_sugerido']}`** a `{t['fps']} fps`",
            f"- **Duración total:** `{t['duration_sec']} s`",
            "",
            "### 2. Ritmo de Edición (Pacing)",
            f"- **Perfil detectado:** {r['pacing_profile']}",
            f"- **Cortes detectados:** `{r['total_cuts']}` cortes (`{r['cuts_per_minute']}` cortes/min) → **Duración media por plano (ASL): `{r['avg_shot_length_sec']} s`**",
            f"- **Cortes en los primeros 6 s (Hook / Cold-Open):** `{r['hook_cuts_0_to_6s']}`",
            "",
            "### 3. Perfil Sonoro",
        ]
        if a.get("has_audio"):
            lines.append(
                f"- **Sonoridad de referencia:** `{a.get('integrated_lufs')} LUFS` | **True Peak:** `{a.get('true_peak_dbtp')} dBTP` | **Rango dinámico (LRA):** `{a.get('loudness_range_lu')} LU`"
            )
            lines.append("- **Adaptación obligatoria Quality Gate:** Ajustar master final a `[-16.0, -13.0] LUFS` y `<= -1.0 dBTP` en `SoundCraft` 48 kHz estéreo.")
        else:
            lines.append("- Sin pista de audio (referencia puramente visual).")

        lines += [
            "",
            "### 4. Paleta Dominante e Inspección Visual Obligatoria",
            f"- **Paleta HEX aproximada:** `{', '.join(v.get('dominant_palette_hex', []))}`",
            f"- **Hoja de contacto 3x3 (inspeccionar con `read_file`):** `{v.get('collage_path', '')}`",
            "- **Checklist visual para Director / Diseñador / Montajista al abrir el collage:**",
            "  1. Posición, tamaño, color y contorno/caja de los subtítulos (`C1` o `Remotion`).",
            "  2. Presencia de gancho superior (`V3`), barra de progreso, lower-thirds o zoom-in dinámico.",
            "  3. Tipo de encuadre (primer plano, plano medio, B-roll, pantalla dividida, gráficos).",
            "  4. Contraste, temperatura de color y grado cinematográfico (`LightCraft`).",
            "",
        ]
        if tr and tr.get("status") == "ok":
            lines += [
                "### 5. Estructura Verbal / Hook (Transcripción Local)",
                f"- **Velocidad estimada:** `{tr.get('estimated_wpm')} palabras/min` (`{tr.get('word_count')} palabras`)",
                f"- **Apertura detectada:** *\"{tr.get('opening_excerpt')}...\"*",
                f"- **Archivos:** `{tr.get('txt')}` | `{tr.get('srt')}`",
                "",
            ]

    return "\n".join(lines).strip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Analiza referencias (videos, textos .txt/.md, PDFs e imagenes) dentro de un proyecto y genera guia de estilo para los agentes."
    )
    parser.add_argument(
        "--project",
        type=str,
        default="",
        help="Carpeta del proyecto (ej. PROYECTOS/2026-12-02_mi-novela). Lee 01_fuentes/referencias y escribe en 00_brief/referencia.",
    )
    parser.add_argument(
        "--input",
        type=str,
        default="",
        help="Archivo o carpeta especifica con referencias (opcional si se pasa --project).",
    )
    parser.add_argument(
        "--out-dir",
        type=str,
        default="",
        help="Carpeta destino para perfil_referencia.json, guia_estilo_referencia.md y collages.",
    )
    parser.add_argument(
        "--transcribir",
        action="store_true",
        help="Transcribir el audio de videos de referencia offline con Faster-Whisper (ov_voice.py).",
    )
    parser.add_argument("--language", type=str, default="es", help="Idioma para transcripcion opcional (default: es).")
    parser.add_argument("--scene-threshold", type=float, default=10.0, help="Umbral scdet para deteccion de cortes (default: 10.0).")
    args = parser.parse_args()

    default_out: Path
    if args.project:
        proj = Path(args.project)
        if not proj.is_absolute():
            cand = (REPO_ROOT / proj).resolve()
            if cand.exists():
                proj = cand
            elif (REPO_ROOT / "PROYECTOS" / proj).exists():
                proj = (REPO_ROOT / "PROYECTOS" / proj).resolve()
            else:
                proj = proj.resolve()
        inp = Path(args.input).resolve() if args.input else (proj / "01_fuentes" / "referencias")
        default_out = proj / "00_brief" / "referencia"
    elif args.input:
        inp = Path(args.input).resolve()
        default_out = (inp.parent if inp.is_file() else inp) / "_analisis_referencia"
    else:
        raise ValueError("Debes indicar --project <PROYECTOS/...> o --input <archivo_o_carpeta>.")

    if not inp.exists():
        raise FileNotFoundError(f"No existe la ruta de referencia: {inp}")

    if inp.is_file():
        candidates = [inp]
    else:
        candidates = sorted([p for p in inp.iterdir() if p.is_file() and p.name != ".gitkeep" and p.name.lower() != "readme.md"])

    videos = [p for p in candidates if p.suffix.lower() in VIDEO_EXTS]
    texts = [p for p in candidates if p.suffix.lower() in TEXT_EXTS]
    pdfs = [p for p in candidates if p.suffix.lower() in PDF_EXTS]
    images = [p for p in candidates if p.suffix.lower() in IMAGE_EXTS]

    if not (videos or texts or pdfs or images):
        payload = {
            "status": "empty",
            "message": f"No se encontraron referencias (videos, textos .txt/.md, PDFs o imagenes) en {inp}.",
            "input": str(inp),
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    out_dir = Path(args.out_dir).resolve() if args.out_dir else default_out
    out_dir.mkdir(parents=True, exist_ok=True)

    video_results = [
        analyze_single_video(
            vp,
            out_dir=out_dir,
            transcribe=args.transcribir,
            language=args.language,
            scene_threshold=args.scene_threshold,
        )
        for vp in videos
    ]
    text_results = [analyze_text_reference(tp) for tp in texts]
    pdf_results = [analyze_pdf_reference(pp, out_dir=out_dir) for pp in pdfs]
    image_results = [analyze_image_reference(ip) for ip in images]

    total = len(video_results) + len(text_results) + len(pdf_results) + len(image_results)
    summary = {
        "status": "ok",
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "source": str(inp),
        "count": total,
        "counts_by_type": {
            "videos": len(video_results),
            "texts": len(text_results),
            "pdfs": len(pdf_results),
            "images": len(image_results),
        },
        "references": video_results,
        "text_references": text_results,
        "pdf_references": pdf_results,
        "image_references": image_results,
    }
    json_path = out_dir / "perfil_referencia.json"
    md_path = out_dir / "guia_estilo_referencia.md"
    json_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    md_path.write_text(
        build_style_guide_md(video_results, text_results, pdf_results, image_results, out_dir),
        encoding="utf-8",
    )

    print(
        json.dumps(
            {
                "status": "ok",
                "count": total,
                "counts_by_type": summary["counts_by_type"],
                "perfil_json": str(json_path),
                "guia_md": str(md_path),
                "collages": [r["visual_profile"]["collage_path"] for r in video_results],
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
