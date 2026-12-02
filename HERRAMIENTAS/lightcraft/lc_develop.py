#!/usr/bin/env python3
"""
lc_develop.py - Revelado y gradación no destructiva de imagen con LightCraft CLI.
Emite lightcraft-manifest.json y lightcraft-manifest-<stem>.json con SHA-256 verificado.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from craft_common import (  # noqa: E402
    emit_dual_manifest,
    get_cli_version_label,
    now_utc,
    probe_image,
    resolve_craft_cli,
    run_cli_checked,
    sha256_file,
)


def develop_image(
    input_path: Path,
    out_path: Path,
    sets: list[str] | None = None,
    preset: str | None = None,
    size: int | None = None,
    quality: int | None = None,
) -> dict:
    """Procesa una fotografía/imagen en LightCraft CLI y emite su manifiesto SHA-256."""
    input_path = input_path.resolve()
    if not input_path.is_file():
        raise FileNotFoundError(f"No existe imagen de entrada: {input_path}")
    out_path = out_path.resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    cli = resolve_craft_cli("lightcraft_cli", "LIGHTCRAFT_CLI", "lightcraft", "lightcraft-cli.exe")
    cmd = [str(cli), "render", str(input_path), "-o", str(out_path)]
    for kv in sets or []:
        cmd += ["--set", kv]
    if preset:
        cmd += ["--preset", preset]
    if size is not None:
        cmd += ["--size", str(size)]
    if quality is not None:
        cmd += ["--quality", str(quality)]

    run_cli_checked(cmd)
    if not out_path.is_file() or out_path.stat().st_size <= 0:
        raise RuntimeError(f"LightCraft no generó imagen válida en: {out_path}")

    img_info = probe_image(out_path)
    manifest = {
        "schema_version": "1.0.0",
        "status": "ok",
        "engine": get_cli_version_label(cli, "LightCraft"),
        "created_utc": now_utc(),
        "input_file": str(input_path),
        "settings": sets or [],
        "preset": preset,
        "output_file": out_path.name,
        "output_path": str(out_path),
        "size_bytes": out_path.stat().st_size,
        "sha256": sha256_file(out_path),
        "width": img_info["width"] if img_info else None,
        "height": img_info["height"] if img_info else None,
        "has_alpha": img_info["has_alpha"] if img_info else False,
    }
    generic_m, specific_m = emit_dual_manifest(out_path.parent, "lightcraft-manifest", out_path.stem, manifest)
    manifest["manifest_path"] = str(generic_m)
    manifest["specific_manifest_path"] = str(specific_m)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="Wrapper determinista de LightCraft CLI")
    parser.add_argument("input_image", help="Imagen o archivo RAW de entrada")
    parser.add_argument("--out", required=True, help="Imagen procesada de salida")
    parser.add_argument("--set", action="append", default=[], help="Ajuste de revelado KEY=VALUE")
    parser.add_argument("--preset", default=None, help="ID de preset")
    parser.add_argument("--size", type=int, default=None, help="Borde largo en píxeles")
    parser.add_argument("--quality", type=int, default=None, help="Calidad JPEG/AVIF/JXL (1..100)")
    args = parser.parse_args()

    res = develop_image(
        input_path=Path(args.input_image),
        out_path=Path(args.out),
        sets=args.set,
        preset=args.preset,
        size=args.size,
        quality=args.quality,
    )
    print(f"[OK] LightCraft revelado: {res['output_path']} (SHA256: {res['sha256'][:16]}...)")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        sys.exit(1)
