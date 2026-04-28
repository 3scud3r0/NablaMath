"""PDF build and merge helpers."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from typing import Optional, Sequence, Tuple


def run_pdflatex(tex_path: Path, runs: int = 2, timeout: int = 240) -> Tuple[Optional[Path], Path, bool, str]:
    pdflatex = shutil.which("pdflatex")
    log_path = tex_path.with_suffix(".compile.log")
    if not pdflatex:
        log_path.write_text("pdflatex not found. TeX generated only.\n", encoding="utf-8")
        return None, log_path, False, "pdflatex not found"

    combined = []
    ok = True
    for i in range(runs):
        proc = subprocess.run(
            [pdflatex, "-interaction=nonstopmode", "-halt-on-error", tex_path.name],
            cwd=str(tex_path.parent),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=timeout,
        )
        combined.append(f"\n--- pdflatex run {i + 1} ---\n{proc.stdout}")
        if proc.returncode != 0:
            ok = False
            break

    log_path.write_text("\n".join(combined), encoding="utf-8", errors="replace")
    pdf_path = tex_path.with_suffix(".pdf")
    if ok and pdf_path.exists() and pdf_path.stat().st_size > 0:
        return pdf_path, log_path, True, "compiled"
    return None, log_path, False, "pdflatex failed"


def merge_pdfs(pdf_paths: Sequence[Path], output_path: Path) -> bool:
    try:
        try:
            from pypdf import PdfWriter
        except Exception:
            from PyPDF2 import PdfWriter

        writer = PdfWriter()
        for p in pdf_paths:
            if p and p.exists():
                writer.append(str(p))
        with output_path.open("wb") as f:
            writer.write(f)
        return output_path.exists() and output_path.stat().st_size > 0
    except Exception:
        return False
