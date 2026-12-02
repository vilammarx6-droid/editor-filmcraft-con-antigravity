#!/usr/bin/env python3
"""
ac_render.py - Motor determinista de animación vectorial 2D con AniCraft CLI.
Emite anim-manifest.json y anim-manifest-<stem>.json con SHA-256 verificado.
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


def render_animation(
    out_path: Path,
    in_arg: str | None = None,
    use_sample: bool = False,
    commands_path: Path | None = None,
    fmt: str | None = None,
    frame_from: int = 1,
    frame_to: int = 15,
    scale: float = 1.0,
    width: int = 1080,
    height: int = 1920,
    fps: int = 30,
) -> dict:
    """Inicializa/edita un proyecto AniCraft y renderiza GIF, PNG o secuencia PNG."""
    cli = resolve_craft_cli("anicraft_cli", "ANICRAFT_CLI", "anicraft", "anicraft-cli.exe")
    out_path = out_path.resolve()

    resolved_fmt = fmt.lower() if fmt else None
    if not resolved_fmt:
        ext = out_path.suffix.lower()
        if ext == ".gif":
            resolved_fmt = "gif"
        elif ext == ".png":
            resolved_fmt = "png"
        else:
            resolved_fmt = "seq"

    if resolved_fmt in ("gif", "png"):
        out_path.parent.mkdir(parents=True, exist_ok=True)
    else:
        out_path.mkdir(parents=True, exist_ok=True)

    is_sample = bool(use_sample or (in_arg and in_arg.strip() == "--sample"))
    project_target = "--sample"
    work_file: Path | None = None

    if not is_sample:
        if not in_arg:
            work_file = (out_path.parent / f"{out_path.stem}.anicraft") if resolved_fmt != "seq" else (out_path / "animacion.anicraft")
        else:
            work_file = Path(in_arg).resolve()
        work_file.parent.mkdir(parents=True, exist_ok=True)
        if not work_file.is_file():
            run_cli_checked(
                [
                    str(cli),
                    "new",
                    "--out",
                    str(work_file),
                    "--width",
                    str(width),
                    "--height",
                    str(height),
                    "--fps",
                    str(fps),
                ]
            )
        project_target = str(work_file)

    if commands_path:
        commands_path = commands_path.resolve()
        if not commands_path.is_file():
            raise FileNotFoundError(f"No existe --commands: {commands_path}")
        run_cmd = [str(cli), "run", project_target, str(commands_path)]
        if work_file:
            run_cmd += ["--save", str(work_file)]
        run_cli_checked(run_cmd)

    if resolved_fmt == "gif":
        run_cli_checked(
            [
                str(cli),
                "gif",
                project_target,
                "--out",
                str(out_path),
                "--from",
                str(frame_from),
                "--to",
                str(frame_to),
                "--scale",
                str(scale),
                "--overwrite",
                "yes",
            ]
        )
        verify_target = out_path
        manifest_dir = out_path.parent
        frames_meta = []
    elif resolved_fmt == "png":
        run_cli_checked(
            [
                str(cli),
                "render",
                project_target,
                "--out",
                str(out_path),
                "--frame",
                str(frame_from),
                "--scale",
                str(scale),
            ]
        )
        verify_target = out_path
        manifest_dir = out_path.parent
        frames_meta = []
    elif resolved_fmt == "seq":
        run_cli_checked(
            [
                str(cli),
                "render-seq",
                project_target,
                "--out-dir",
                str(out_path),
                "--from",
                str(frame_from),
                "--to",
                str(frame_to),
                "--scale",
                str(scale),
            ]
        )
        seq_files = sorted(out_path.glob("*.png"))
        if not seq_files:
            raise RuntimeError(f"AniCraft no generó fotogramas PNG en: {out_path}")
        verify_target = seq_files[0]
        manifest_dir = out_path.parent
        frames_meta = [{"file": f.name, "sha256": sha256_file(f), "size_bytes": f.stat().st_size} for f in seq_files]
    else:
        raise ValueError(f"Formato no soportado: {resolved_fmt}")

    if not verify_target.is_file() or verify_target.stat().st_size <= 0:
        raise RuntimeError(f"AniCraft no produjo salida verificable en: {verify_target}")

    img_info = probe_image(verify_target)
    manifest = {
        "schema_version": "1.0.0",
        "status": "ok",
        "engine": get_cli_version_label(cli, "AniCraft"),
        "created_utc": now_utc(),
        "format": resolved_fmt,
        "source_project": project_target,
        "output_file": verify_target.name if resolved_fmt != "seq" else f"{out_path.name}/{verify_target.name}",
        "output_path": str(verify_target if resolved_fmt != "seq" else out_path),
        "size_bytes": verify_target.stat().st_size,
        "sha256": sha256_file(verify_target),
        "width": img_info["width"] if img_info else None,
        "height": img_info["height"] if img_info else None,
        "has_alpha": img_info["has_alpha"] if img_info else False,
        "frames_count": len(frames_meta) if frames_meta else (frame_to - frame_from + 1 if resolved_fmt == "gif" else 1),
        "frames": frames_meta,
    }
    generic_m, specific_m = emit_dual_manifest(manifest_dir, "anim-manifest", out_path.stem, manifest)
    manifest["manifest_path"] = str(generic_m)
    manifest["specific_manifest_path"] = str(specific_m)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="Wrapper determinista de AniCraft CLI")
    parser.add_argument("--in", dest="input_file", default=None, help="Archivo .anicraft o --sample")
    parser.add_argument("--sample", action="store_true", help="Usar escena demo incluida en AniCraft")
    parser.add_argument("--commands", default=None, help="Script JSON de comandos AniCraft")
    parser.add_argument("--out", required=True, help="Archivo .gif/.png o carpeta destino para seq")
    parser.add_argument("--format", choices=["gif", "png", "seq"], default=None)
    parser.add_argument("--from", dest="frame_from", type=int, default=1)
    parser.add_argument("--to", dest="frame_to", type=int, default=15)
    parser.add_argument("--scale", type=float, default=1.0)
    parser.add_argument("--width", type=int, default=1080)
    parser.add_argument("--height", type=int, default=1920)
    parser.add_argument("--fps", type=int, default=30)
    args = parser.parse_args()

    res = render_animation(
        out_path=Path(args.out),
        in_arg=args.input_file,
        use_sample=args.sample,
        commands_path=Path(args.commands) if args.commands else None,
        fmt=args.format,
        frame_from=args.frame_from,
        frame_to=args.frame_to,
        scale=args.scale,
        width=args.width,
        height=args.height,
        fps=args.fps,
    )
    print(f"[OK] AniCraft renderizado ({res['format']}): {res['output_path']} (SHA256: {res['sha256'][:16]}...)")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        sys.exit(1)
