"""Standalone exhaustive calculator module."""

from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

try:
    import numpy as np
except Exception:  # pragma: no cover
    np = None

from ..render.latex_document import LatexDocument, PDFBuildResult
from ..utils import safe_number, tex_escape


@dataclass
class CalculationStep:
    title: str
    latex: str
    explanation: str
    numeric_result: Optional[str] = None


class ExhaustiveCalculatorModule:
    """Generate step-by-step calculations rendered as LaTeX."""

    def quadratic_steps(self, a: float, b: float, c_: float) -> list[CalculationStep]:
        D = b * b - 4 * a * c_
        sqrtD = math.sqrt(D) if D >= 0 else float("nan")
        x1 = (-b + sqrtD) / (2 * a) if D >= 0 else float("nan")
        x2 = (-b - sqrtD) / (2 * a) if D >= 0 else float("nan")
        return [
            CalculationStep("Original equation", fr"{a}x^2 + {b}x + {c_} = 0", "Identify coefficients."),
            CalculationStep("Discriminant", fr"\Delta=b^2-4ac=({b})^2-4({a})({c_})={D}", "The discriminant determines the number and type of roots."),
            CalculationStep("Quadratic formula", fr"x=\frac{{-b\pm\sqrt{{\Delta}}}}{{2a}}=\frac{{{-b}\pm\sqrt{{{D}}}}}{{{2*a}}}", "Substitute the discriminant into the closed form."),
            CalculationStep("Roots", fr"x_1={safe_number(x1)},\qquad x_2={safe_number(x2)}", "Final roots.", f"x1={x1}, x2={x2}"),
        ]

    def derivative_steps(self) -> list[CalculationStep]:
        return [
            CalculationStep("Function", r"f(x)=x^4-3x^3+2x^2-7x+5", "Polynomial derivative example."),
            CalculationStep("Linearity", r"\dv{x}\left(x^4-3x^3+2x^2-7x+5\right)=\dv{x}x^4-3\dv{x}x^3+2\dv{x}x^2-7\dv{x}x+\dv{x}5", "Derivative distributes over addition."),
            CalculationStep("Power rule", r"\dv{x}x^n=nx^{n-1}", "Apply the power rule term by term."),
            CalculationStep("Final derivative", r"f'(x)=4x^3-9x^2+4x-7", "Simplified derivative."),
            CalculationStep("Second derivative", r"f''(x)=12x^2-18x+4", "Apply derivative again."),
        ]

    def integral_steps(self) -> list[CalculationStep]:
        return [
            CalculationStep("Integral", r"I=\int_0^1 (3x^2+2x+1)\,dx", "Definite polynomial integral."),
            CalculationStep("Antiderivative", r"\int (3x^2+2x+1)\,dx=x^3+x^2+x+C", "Integrate term by term."),
            CalculationStep("Fundamental theorem", r"I=\left[x^3+x^2+x\right]_0^1=(1+1+1)-0=3", "Evaluate endpoint difference."),
        ]

    def matrix_steps(self) -> list[CalculationStep]:
        if np is not None:
            A = np.array([[2, 1], [3, 4]], dtype=float)
            B = np.array([[5, -1], [2, 0]], dtype=float)
            Cmat = A @ B
            numeric = str(Cmat)
        else:
            numeric = "[[12, -2], [23, -3]]"
        return [
            CalculationStep("Matrices", r"A=\begin{bmatrix}2&1\\3&4\end{bmatrix},\quad B=\begin{bmatrix}5&-1\\2&0\end{bmatrix}", "Define matrices."),
            CalculationStep("Product definition", r"(AB)_{ij}=\sum_{k=1}^{2}A_{ik}B_{kj}", "Matrix multiplication rule."),
            CalculationStep("Result", r"AB=\begin{bmatrix}12&-2\\23&-3\end{bmatrix}", "Final product.", numeric),
        ]

    def build_report(self, output_dir: Path, pages_target: int = 40) -> PDFBuildResult:
        doc = LatexDocument(
            title="NablaMath Exhaustive Calculator Module - Step-by-Step Rendered Calculations",
            author="NablaMath Modular Engine",
            output_dir=output_dir,
            filename="NablaMath_Calculator_Professional_Report",
        )
        cases = [
            ("Quadratic calculation", self.quadratic_steps(2, -7, 3)),
            ("Polynomial derivative", self.derivative_steps()),
            ("Polynomial integral", self.integral_steps()),
            ("Matrix multiplication", self.matrix_steps()),
        ]
        for title, steps in cases:
            doc.add(fr"\section{{{tex_escape(title)}}}")
            for step in steps:
                doc.add(fr"""
                \subsection{{{tex_escape(step.title)}}}
                {tex_escape(step.explanation)}
                \begin{{derivationbox}}
                \[
                {step.latex}
                \]
                \end{{derivationbox}}
                """)
                if step.numeric_result:
                    doc.add(fr"\begin{{resultbox}} {tex_escape(step.numeric_result)} \end{{resultbox}}")

        self._append_calculation_ledger(doc, pages_target)
        return doc.build_pdf()

    def _append_calculation_ledger(self, doc: LatexDocument, pages_target: int) -> None:
        doc.add(r"\section{Extended calculation ledger}")
        n_sections = max(3, pages_target // 5)
        for k in range(1, n_sections + 1):
            a = 1 + (k % 5)
            b = -2.0 - 0.35 * k
            c0 = 0.1 * k
            D = b * b - 4 * a * c0
            doc.add(fr"""
            \subsection{{Ledger case {k}: quadratic audit}}
            \begin{{align}}
            a &= {a}, & b &= {safe_number(b)}, & c &= {safe_number(c0)} \\
            \Delta &= b^2-4ac = ({safe_number(b)})^2 - 4({a})({safe_number(c0)}) = {safe_number(D)}
            \end{{align}}
            """)
            if D >= 0:
                x1 = (-b + math.sqrt(D)) / (2 * a)
                x2 = (-b - math.sqrt(D)) / (2 * a)
                doc.add(fr"""
                \begin{{align}}
                x_1 &= \frac{{-b+\sqrt{{\Delta}}}}{{2a}} = {safe_number(x1)} \\
                x_2 &= \frac{{-b-\sqrt{{\Delta}}}}{{2a}} = {safe_number(x2)}
                \end{{align}}
                """)
            else:
                doc.add(r"\[\Delta<0\Rightarrow \text{complex roots.}\]")
