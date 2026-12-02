#!/usr/bin/env python3
"""
pf_extract.py - Extracción de texto, metadata y páginas PNG desde documentos PDF con PdfCraft CLI.
Emite pdf-manifest.json y pdf-manifest-<stem>.json con SHA-256 verificado.
"""

from __future__ import annotations

import argparse
import json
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


def _parse_pages_spec(spec: str | None) -> list[int]:
    if not spec:
        return []
    pages: list[int] = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a_str, b_str = part.split("-", 1)
            a, b = int(a_str), int(b_str)
            if a <= 0 or b < a:
                raise ValueError(f"Rango de páginas inválido: {part}")
            pages.extend(range(a, b + 1))
        else:
            p = int(part)
            if p <= 0:
                raise ValueError(f"Número de página inválido: {part}")
            pages.append(p)
    return list(dict.fromkeys(pages))


def extract_pdf(
    input_pdf: Path,
    out_dir: Path,
    pages_spec: str | None = None,
    dpi: int = 150,
) -> dict:
    """Extrae info JSON, texto UTF-8 y páginas PNG desde un PDF con PdfCraft CLI."""
    input_pdf = input_pdf.resolve()
    if not input_pdf.is_file():
        raise FileNotFoundError(f"No existe archivo PDF: {input_pdf}")

    out_dir = out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    cli = resolve_craft_cli("pdfcraft_cli", "PDFCRAFT_CLI", "pdfcraft", "pdfcraft-cli.exe")

    info_res = run_cli_checked([str(cli), "info", str(input_pdf)])
    info_path = out_dir / "pdf_info.json"
    info_path.write_text(info_res.stdout.strip() + "\n", encoding="utf-8")
    try:
        info_json = json.loads(info_res.stdout)
    except Exception:
        info_json = {}

    text_res = run_cli_checked([str(cli), "text", str(input_pdf)])
    text_path = out_dir / "extracted_text.txt"
    text_path.write_text(text_res.stdout, encoding="utf-8")

    rendered_pages = []
    for page_num in _parse_pages_spec(pages_spec):
        page_out = out_dir / f"page_{page_num:02d}.png"
        run_cli_checked(
            [str(cli), "render", str(input_pdf), "--page", str(page_num), "--dpi", str(dpi), "--out", str(page_out)]
        )
        if not page_out.is_file() or page_out.stat().st_size <= 0:
            raise RuntimeError(f"PdfCraft no renderizó la página {page_num} en: {page_out}")
        img_info = probe_image(page_out)
        rendered_pages.append(
            {
                "page": page_num,
                "file": page_out.name,
                "size_bytes": page_out.stat().st_size,
                "sha256": sha256_file(page_out),
                "width": img_info["width"] if img_info else None,
                "height": img_info["height"] if img_info else None,
            }
        )

    manifest = {
        "schema_version": "1.0.0",
        "status": "ok",
        "engine": get_cli_version_label(cli, "PdfCraft"),
        "created_utc": now_utc(),
        "source_pdf": str(input_pdf),
        "source_sha256": sha256_file(input_pdf),
        "info_file": info_path.name,
        "pages_count": info_json.get("pages") if isinstance(info_json, dict) else None,
        "text_file": text_path.name,
        "output_file": text_path.name,
        "output_path": str(text_path),
        "size_bytes": text_path.stat().st_size,
        "sha256": sha256_file(text_path),
        "rendered_pages": rendered_pages,
    }
    generic_m, specific_m = emit_dual_manifest(out_dir, "pdf-manifest", input_pdf.stem, manifest)
    manifest["manifest_path"] = str(generic_m)
    manifest["specific_manifest_path"] = str(specific_m)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="Wrapper determinista de PdfCraft CLI")
    parser.add_argument("input_pdf", help="Documento PDF fuente")
    parser.add_argument("--out-dir", required=True, help="Carpeta destino para texto, info y páginas")
    parser.add_argument("--pages", default=None, help="Páginas a renderizar a PNG (ej: 1,2 o 1-3)")
    parser.add_argument("--dpi", type=int, default=150, help="Resolución DPI para PNG")
    args = parser.parse_args()

    res = extract_pdf(
        input_pdf=Path(args.input_pdf),
        out_dir=Path(args.out_dir),
        pages_spec=args.pages,
        dpi=args.dpi,
    )
    print(f"[OK] PdfCraft procesado: {res['output_path']} (Páginas renderizadas: {len(res['rendered_pages'])})")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        sys.exit(1)
