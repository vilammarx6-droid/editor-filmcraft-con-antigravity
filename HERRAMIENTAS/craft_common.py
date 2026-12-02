#!/usr/bin/env python3
"""Utilidades compartidas para los wrappers deterministas de la Suite ArtCraft."""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from datetime import datetime, timezone
from glob import glob
from pathlib import Path


IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp", ".tif", ".tiff"}


def _semver_key(path_str: str) -> tuple[int, int, int]:
    match = re.search(r"(\d+)\.(\d+)\.(\d+)", path_str)
    if not match:
        return (0, 0, 0)
    return tuple(int(part) for part in match.groups())


def now_utc() -> str:
    """Retorna marca temporal ISO-8601 en UTC."""
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def sha256_file(path: str | Path) -> str:
    """Calcula el hash SHA-256 en mayúsculas de un archivo existente."""
    target = Path(path)
    h = hashlib.sha256()
    with target.open("rb") as fh:
        while True:
            chunk = fh.read(1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest().upper()


def resolve_craft_cli(config_key: str, env_var: str, app_folder: str, exe_name: str) -> Path:
    """Resuelve un binario CLI Craft priorizando config.local.json, env var y semver más reciente."""
    env_val = os.environ.get(env_var, "").strip()
    if env_val and Path(env_val).is_file():
        return Path(env_val).resolve()

    cfg_path = Path(__file__).resolve().with_name("config.local.json")
    if cfg_path.is_file():
        try:
            with cfg_path.open("r", encoding="utf-8-sig") as fh:
                cfg = json.load(fh)
            cand = str(cfg.get(config_key, "")).strip()
            if cand and Path(cand).is_file():
                return Path(cand).resolve()
        except Exception:
            pass

    tools_dir = Path(os.path.expanduser("~/.gemini/antigravity/scratch/craft_tools")) / app_folder
    candidates = glob(str(tools_dir / "*" / exe_name)) + glob(str(tools_dir / exe_name))
    valid = sorted((c for c in candidates if Path(c).is_file()), key=_semver_key, reverse=True)
    if valid:
        return Path(valid[0]).resolve()

    raise FileNotFoundError(
        f"No se encontró {exe_name} (config_key={config_key}, env={env_var}). Ejecuta setup-entorno.ps1"
    )


def get_cli_version_label(cli: Path, display_name: str) -> str:
    """Obtiene la etiqueta de versión de un binario Craft CLI."""
    try:
        res = subprocess.run(
            [str(cli), "--version"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=5,
        )
        if res.returncode == 0 and res.stdout.strip():
            first_line = res.stdout.strip().splitlines()[0].strip()
            m = re.search(r"(\d+\.\d+\.\d+)", first_line)
            if m:
                return f"{display_name} CLI {m.group(1)}"
    except Exception:
        pass
    return f"{display_name} CLI"


def run_cli_checked(cmd: list[str], cwd: Path | None = None) -> subprocess.CompletedProcess:
    """Ejecuta un subproceso Craft CLI y falla con detalle si devuelve exit != 0."""
    res = subprocess.run(
        [str(x) for x in cmd],
        cwd=str(cwd) if cwd else None,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if res.returncode != 0:
        raise RuntimeError(
            "Fallo Craft CLI:\n"
            f"  cmd: {' '.join(str(x) for x in cmd)}\n"
            f"  exit: {res.returncode}\n"
            f"  stdout: {res.stdout.strip()}\n"
            f"  stderr: {res.stderr.strip()}"
        )
    return res


def probe_image(path: Path) -> dict | None:
    """Inspecciona ancho, alto, modo y canal alfa de una imagen usando Pillow."""
    if path.suffix.lower() not in IMAGE_SUFFIXES or not path.is_file():
        return None
    from PIL import Image

    with Image.open(path) as img:
        has_alpha = "A" in img.getbands() or (img.mode == "P" and "transparency" in img.info)
        return {
            "width": img.width,
            "height": img.height,
            "mode": img.mode,
            "has_alpha": bool(has_alpha),
        }


def emit_dual_manifest(
    out_dir: Path,
    generic_name: str,
    specific_stem: str,
    payload: dict,
) -> tuple[Path, Path]:
    """Escribe el manifiesto genérico (<generic_name>.json) y específico (<generic_name>-<stem>.json)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    safe_stem = re.sub(r"[^A-Za-z0-9._-]+", "_", specific_stem).strip("_") or "output"
    generic_path = out_dir / f"{generic_name}.json"
    specific_path = out_dir / f"{generic_name}-{safe_stem}.json"
    serialized = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    generic_path.write_text(serialized, encoding="utf-8")
    specific_path.write_text(serialized, encoding="utf-8")
    return generic_path, specific_path
