#!/usr/bin/env python3
"""
card_render.py - Motor unificado de tarjetas editoriales, slides transparentes y UI cards
usando DeckCraft CLI, DesignCraft CLI o FigCraft CLI con manifiesto SHA-256.
"""

from __future__ import annotations

import argparse
import sys
import tempfile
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


def _render_deckcraft(
    cli: Path,
    out_path: Path,
    in_path: Path | None,
    cmds: list[str],
    script_path: Path | None,
    slide: int,
    scale: float,
    transparent: bool,
) -> None:
    ext = out_path.suffix.lower()
    with tempfile.TemporaryDirectory(prefix="deckcraft_") as tmp_dir:
        work_deck = Path(tmp_dir) / "work.deckcraft"
        has_edits = bool(cmds or script_path)

        if has_edits:
            run_cmd = [str(cli), "run"]
            if in_path:
                run_cmd += ["--in", str(in_path)]
            if script_path:
                run_cmd += ["--cmd-file", str(script_path)]
            if cmds:
                # Escribir comandos inline a archivo temporal para evitar pérdida de comillas en Windows argv.
                inline_file = Path(tmp_dir) / "inline_cmds.txt"
                lines = []
                for c in cmds:
                    if "=" in c:
                        cmd_id, json_part = c.split("=", 1)
                        lines.append(f"{cmd_id.strip()}={json_part.strip()}")
                    else:
                        lines.append(c.strip())
                inline_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
                run_cmd += ["--cmd-file", str(inline_file)]
            if ext in (".gif", ".pdf", ".pptx") and not transparent:
                run_cmd += ["--export", str(out_path)]
                run_cli_checked(run_cmd)
                return
            run_cmd += ["--save", str(work_deck)]
            run_cli_checked(run_cmd)
            source_deck = work_deck
        else:
            source_deck = in_path if in_path else None

        if ext in (".gif", ".pdf", ".pptx") and not transparent:
            run_cmd = [str(cli), "run"]
            if source_deck:
                run_cmd += ["--in", str(source_deck)]
            else:
                run_cmd += ["--sample"]
            run_cmd += ["--export", str(out_path)]
            run_cli_checked(run_cmd)
            return

        render_cmd = [str(cli), "render"]
        render_cmd.append(str(source_deck) if source_deck else "--sample")
        render_cmd += ["--slide", str(slide), "--scale", str(scale)]
        if transparent:
            render_cmd.append("--transparent")
        # En deckcraft-cli render el destino OUT es argumento posicional final.
        render_cmd.append(str(out_path))
        run_cli_checked(render_cmd)


def _render_designcraft(
    cli: Path,
    out_path: Path,
    in_path: Path | None,
    cmds: list[str],
    slide: int,
    scale: float,
) -> None:
    run_cmd = [str(cli), "run"]
    if in_path:
        run_cmd += ["--in", str(in_path)]
    elif not cmds:
        run_cmd.append("--sample")
    for c in cmds:
        run_cmd += ["--cmd", c]
    run_cmd += ["--page", str(slide + 1), "--scale", str(scale), "--export", str(out_path)]
    run_cli_checked(run_cmd)


def _render_figcraft(
    cli: Path,
    out_path: Path,
    in_path: Path | None,
    script_path: Path | None,
    scale: float,
) -> None:
    if script_path:
        run_cmd = [str(cli), "run", str(script_path)]
        if in_path:
            run_cmd += ["--in", str(in_path)]
        run_cmd += ["--out", str(out_path)]
        run_cli_checked(run_cmd)
        return

    if not in_path:
        raise ValueError("FigCraft requiere --script <commands.json> o --in <archivo.figcraft>")
    export_cmd = [str(cli), "export", "--out", str(out_path), "--scale", str(scale), str(in_path)]
    run_cli_checked(export_cmd)


def render_card(
    engine: str,
    out_path: Path,
    in_path: Path | None = None,
    cmds: list[str] | None = None,
    script_path: Path | None = None,
    slide: int = 0,
    scale: float = 2.0,
    transparent: bool = False,
) -> dict:
    """Genera tarjeta/diapositiva usando el motor Craft especificado y emite manifiesto SHA-256."""
    engine = engine.lower().strip()
    out_path = out_path.resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if in_path:
        in_path = in_path.resolve()
        if not in_path.is_file():
            raise FileNotFoundError(f"No existe --in: {in_path}")
    if script_path:
        script_path = script_path.resolve()
        if not script_path.is_file():
            raise FileNotFoundError(f"No existe --script: {script_path}")

    cmd_list = cmds or []
    engine_map = {
        "deckcraft": ("deckcraft_cli", "DECKCRAFT_CLI", "deckcraft", "deckcraft-cli.exe", "DeckCraft"),
        "designcraft": ("designcraft_cli", "DESIGNCRAFT_CLI", "designcraft", "designcraft-cli.exe", "DesignCraft"),
        "figcraft": ("figcraft_cli", "FIGCRAFT_CLI", "figcraft", "figcraft-cli.exe", "FigCraft"),
    }
    if engine not in engine_map:
        raise ValueError(f"Engine no soportado: {engine}")

    cfg_key, env_var, app_dir, exe_name, display = engine_map[engine]
    cli = resolve_craft_cli(cfg_key, env_var, app_dir, exe_name)

    if engine == "deckcraft":
        _render_deckcraft(cli, out_path, in_path, cmd_list, script_path, slide, scale, transparent)
    elif engine == "designcraft":
        _render_designcraft(cli, out_path, in_path, cmd_list, slide, scale)
    else:
        _render_figcraft(cli, out_path, in_path, script_path, scale)

    if not out_path.is_file() or out_path.stat().st_size <= 0:
        raise RuntimeError(f"{display} no generó una salida válida en: {out_path}")

    img_info = probe_image(out_path)
    manifest = {
        "schema_version": "1.0.0",
        "status": "ok",
        "engine": get_cli_version_label(cli, display),
        "created_utc": now_utc(),
        "input_file": str(in_path) if in_path else None,
        "output_file": out_path.name,
        "output_path": str(out_path),
        "size_bytes": out_path.stat().st_size,
        "sha256": sha256_file(out_path),
        "width": img_info["width"] if img_info else None,
        "height": img_info["height"] if img_info else None,
        "has_alpha": img_info["has_alpha"] if img_info else False,
        "transparent_requested": transparent,
    }
    generic_m, specific_m = emit_dual_manifest(out_path.parent, "card-manifest", out_path.stem, manifest)
    manifest["manifest_path"] = str(generic_m)
    manifest["specific_manifest_path"] = str(specific_m)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="Wrapper unificado para DeckCraft, DesignCraft y FigCraft")
    parser.add_argument("--engine", required=True, choices=["deckcraft", "designcraft", "figcraft"])
    parser.add_argument("--out", required=True, help="Archivo de salida (.png, .pdf, .gif, etc.)")
    parser.add_argument("--in", dest="input_file", default=None, help="Archivo fuente .deckcraft/.designcraft/.figcraft")
    parser.add_argument("--cmd", action="append", default=[], help="Comando inline ID=JSON (DeckCraft/DesignCraft)")
    parser.add_argument("--script", default=None, help="Archivo de comandos (.txt para DeckCraft, .json para FigCraft)")
    parser.add_argument("--slide", type=int, default=0, help="Índice 0-based de diapositiva o página")
    parser.add_argument("--scale", type=float, default=2.0, help="Factor de escala")
    parser.add_argument("--transparent", action="store_true", help="Dejar fondo transparente en DeckCraft PNG")
    args = parser.parse_args()

    res = render_card(
        engine=args.engine,
        out_path=Path(args.out),
        in_path=Path(args.input_file) if args.input_file else None,
        cmds=args.cmd,
        script_path=Path(args.script) if args.script else None,
        slide=args.slide,
        scale=args.scale,
        transparent=args.transparent,
    )
    print(f"[OK] {res['engine']} renderizado: {res['output_path']} (SHA256: {res['sha256'][:16]}...)")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        sys.exit(1)
