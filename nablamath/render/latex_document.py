"""Reusable LaTeX document primitives."""

from __future__ import annotations

import textwrap
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Optional

from ..build.pdf_tools import run_pdflatex
from ..utils import ensure_dir, tex_escape


@dataclass
class PDFBuildResult:
    tex_path: Path
    pdf_path: Optional[Path]
    log_path: Path
    success: bool
    message: str
    assets: Dict[str, str] = field(default_factory=dict)


class LatexDocument:
    def __init__(self, title: str, author: str, output_dir: Path, filename: str):
        self.title = title
        self.author = author
        self.output_dir = ensure_dir(output_dir)
        self.filename = filename
        self.parts: list[str] = []
        self.assets: Dict[str, str] = {}

    def add(self, latex: str) -> None:
        self.parts.append(textwrap.dedent(latex).strip() + "\n")

    def header(self) -> str:
        return textwrap.dedent(fr"""
        \documentclass[11pt,a4paper]{{article}}
        \usepackage[utf8]{{inputenc}}
        \usepackage[T1]{{fontenc}}
        \usepackage{{lmodern,microtype,amsmath,amssymb,amsfonts,mathtools,bm,physics}}
        \usepackage{{geometry,booktabs,longtable,array,multirow,graphicx,float,xcolor,hyperref,fancyhdr,listings,tcolorbox,enumitem,caption}}
        \geometry{{margin=1.35cm}}
        \hypersetup{{colorlinks=true, linkcolor=blue!55!black, urlcolor=blue!60!black, citecolor=blue!60!black}}
        \pagestyle{{fancy}}
        \fancyhf{{}}
        \lhead{{NablaMath Professional LaTeX Engine}}
        \rhead{{\leftmark}}
        \cfoot{{\thepage}}
        \setlength{{\parskip}}{{0.45em}}
        \setlength{{\parindent}}{{0pt}}
        \newtcolorbox{{derivationbox}}{{colback=blue!2!white,colframe=blue!45!black,title=Derivation}}
        \newtcolorbox{{resultbox}}{{colback=green!2!white,colframe=green!45!black,title=Result}}
        \title{{{tex_escape(self.title)}}}
        \author{{{tex_escape(self.author)}}}
        \date{{\today}}
        \begin{{document}}
        \maketitle
        \tableofcontents
        \newpage
        """)

    def footer(self) -> str:
        return "\n\\end{document}\n"

    def write_tex(self) -> Path:
        tex_path = self.output_dir / f"{self.filename}.tex"
        tex_path.write_text(self.header() + "\n".join(self.parts) + self.footer(), encoding="utf-8")
        return tex_path

    def build_pdf(self, runs: int = 2) -> PDFBuildResult:
        tex_path = self.write_tex()
        pdf_path, log_path, ok, msg = run_pdflatex(tex_path, runs=runs)
        return PDFBuildResult(tex_path=tex_path, pdf_path=pdf_path, log_path=log_path, success=ok, message=msg, assets=self.assets)
