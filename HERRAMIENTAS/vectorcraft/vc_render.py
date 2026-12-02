#!/usr/bin/env python3
"""
vc_render.py - Motor determinista de ilustración vectorial y conversión SVG/AI -> PNG RGBA con VectorCraft CLI.
Emite vector-manifest.json y vector-manifest-<stem>.json con SHA-256 verificado.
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


def render_vector(
    out_path: Path,
    in_path: Path | None = None,
    commands_path: Path | None = None,
    scale: float | None = None,
    ppi: int | None = None,
) -> dict:
    """Ejecuta VectorCraft CLI (convert o run) y verifica el archivo generado."""
    cli = resolve_craft_cli("vectorcraft_cli", "VECTORCRAFT_CLI", "vectorcraft", "vectorcraft-cli.exe")
    out_path = out_path.resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    if commands_path:
        commands_path = commands_path.resolve()
        if not commands_path.is_file():
            raise FileNotFoundError(f"No existe --commands: {commands_path}")
        cmd = [str(cli), "run"]
        if in_path:
            in_path = in_path.resolve()
            if not in_path.is_file():
                raise FileNotFoundError(f"No existe archivo de entrada: {in_path}")
            cmd += ["--in", str(in_path)]
        cmd += ["--commands", str(commands_path), "--export", str(out_path)]
        if ppi is not None:
            cmd += ["--ppi", str(ppi)]
        elif scale is not None:
            cmd += ["--scale", str(scale)]
    else:
        if not in_path:
            raise ValueError("Debe especificar --svg / --in o --commands.")
        in_path = in_path.resolve()
        if not in_path.is_file():
            raise FileNotFoundError(f"No existe archivo de entrada: {in_path}")
        cmd = [str(cli), "convert", str(in_path), str(out_path)]
        if ppi is not None:
            cmd += ["--ppi", str(ppi)]
        elif scale is not None:
            cmd += ["--scale", str(scale)]

    run_cli_checked(cmd)
    if not out_path.is_file() or out_path.stat().st_size <= 0:
        raise RuntimeError(f"VectorCraft no generó una salida válida en: {out_path}")

    img_info = probe_image(out_path)
    manifest = {
        "schema_version": "1.0.0",
        "status": "ok",
        "engine": get_cli_version_label(cli, "VectorCraft"),
        "created_utc": now_utc(),
        "input_file": str(in_path) if in_path else None,
        "commands_file": str(commands_path) if commands_path else None,
        "output_file": out_path.name,
        "output_path": str(out_path),
        "size_bytes": out_path.stat().st_size,
        "sha256": sha256_file(out_path),
        "width": img_info["width"] if img_info else None,
        "height": img_info["height"] if img_info else None,
        "has_alpha": img_info["has_alpha"] if img_info else (out_path.suffix.lower() == ".svg"),
    }
    generic_m, specific_m = emit_dual_manifest(out_path.parent, "vector-manifest", out_path.stem, manifest)
    manifest["manifest_path"] = str(generic_m)
    manifest["specific_manifest_path"] = str(specific_m)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="Wrapper determinista de VectorCraft CLI")
    parser.add_argument("--svg", help="Archivo SVG/vector de entrada (alias de --in)")
    parser.add_argument("--in", dest="input_file", help="Archivo de entrada (.svg, .vectorcraft, .ai, .eps)")
    parser.add_argument("--commands", help="Script JSON/JSONL de comandos VectorCraft")
    parser.add_argument("--out", required=True, help="Ruta de salida (.png, .svg, .pdf, etc.)")
    parser.add_argument("--scale", type=float, default=None, help="Escala raster (px/pt)")
    parser.add_argument("--ppi", type=int, default=None, help="Resolución raster en PPI")
    args = parser.parse_args()

    src = args.svg or args.input_file
    res = render_vector(
        out_path=Path(args.out),
        in_path=Path(src) if src else None,
        commands_path=Path(args.commands) if args.commands else None,
        scale=args.scale,
        ppi=args.ppi,
    )
    print(f"[OK] VectorCraft renderizado: {res['output_path']} (SHA256: {res['sha256'][:16]}...)")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        sys.exit(1)
