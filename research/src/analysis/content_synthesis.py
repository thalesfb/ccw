"""Render content summaries from the existing corpus, without running a search."""

from __future__ import annotations

import argparse
import csv
import re
from collections import Counter
from pathlib import Path

from .study_codes import code_by_key

ROOT = Path(__file__).resolve().parents[3]
GROUPS = {
    "quantitative_descriptive": "Quantitativo descritivo",
    "quantitative_nonrandomized": "Quantitativo não randomizado",
    "quantitative_randomized": "Quantitativo randomizado",
    "mixed_methods": "Métodos mistos",
    "qualitative": "Qualitativo",
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def study_rows(root: Path = ROOT) -> list[dict[str, str]]:
    return read_csv(root / "research/data/study_synthesis_current.csv")


def mmat_counts(root: Path = ROOT) -> dict[str, dict[str, dict[str, int]]]:
    included = {row["study_key"] for row in read_csv(root / "research/data/current_synthesis_scope.csv")
                if row["record_status"] == "included_empirical_core"}
    # Only appraised records are counted; a record kept in the selection without a
    # verifiable copy has no MMAT answers (design_pending) and stays out of the tables.
    rows = [row for row in read_csv(root / "research/data/mmat_reassessment_current.csv")
            if row["study_key"] in included and row["design"] != "design_pending"]
    groups = {"screening": rows}
    groups.update({key: [row for row in rows if row["design"] == key]
                   for key in sorted({row["design"] for row in rows})})
    return {group: {criterion: dict(Counter(row[criterion] for row in selected))
                    for criterion in (("s1", "s2") if group == "screening"
                                      else ("q1", "q2", "q3", "q4", "q5"))}
            for group, selected in groups.items()}


def tex(value: str) -> str:
    replacements = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%",
                    "_": r"\_", "#": r"\#", "$": r"\$", "{": r"\{", "}": r"\}"}
    escaped = "".join(replacements.get(char, char) for char in value)
    escaped = escaped.replace("/", r"/\allowbreak{}")
    return re.sub(r"\b(Random Forest|Naive Bayes|feedforward|wrapper|jigsaw|stacking|feedback|deep learning|transformers|macro-average)\b",
                  lambda match: r"\textit{" + match[0] + "}", escaped)


def component_counts(root: Path = ROOT) -> dict[str, dict[str, dict[str, int]]]:
    rows = read_csv(root / "research/data/mmat_component_reassessment_current.csv")
    return {design: {f"c{i}": dict(Counter(row[f"c{i}"] for row in rows if row["design"] == design))
                     for i in range(1, 6)} for design in sorted({row["design"] for row in rows})}


def longtable(
    caption: str,
    label: str,
    widths: str,
    headers: list[str],
    rows: list[list[str]],
    *,
    caption_width_rows: list[list[str]] | None = None,
) -> str:
    heading = " & ".join(r"\textbf{" + header + "}" for header in headers) + r" \\ \hline"
    width_measurement = [
        r"\settowidth{\LTcapwidth}{\begin{tabular}{" + widths + "}",
        heading,
        *[" & ".join(row) + r" \\" for row in (caption_width_rows or [])],
        r"\end{tabular}}",
    ]
    return "\n".join([
        r"\begingroup\setlength{\tabcolsep}{3pt}\def\LTcaptype{quadro}",
        rf"\TCCQuadroSetup{{{label}}}",
        r"\setlength{\LTleft}{\fill}",
        r"\setlength{\LTright}{\fill}",
        *width_measurement,
        r"\renewcommand{\arraystretch}{1.12}",
        r"\begin{longtable}{" + widths + "}",
        r"\caption{" + caption + r"}\label{" + label + r"}\\\hline",
        heading, r"\endfirsthead",
        r"\multicolumn{" + str(len(headers)) + r"}{c}{{\TCCQuadroCaption\quadroname\ \thequadro\ -- Continuação}}\\\hline",
        heading, r"\endhead", r"\hline\endfoot\hline\endlastfoot",
        *[" & ".join(row) + r" \\ \hline" for row in rows],
        r"\end{longtable}", r"\TCCQuadroFonte{Elaborado pelo autor (2026).}",
        r"\endgroup", "",
    ])


def count_table(caption: str, label: str, widths: str, headers: list[str], rows: list[list[str]]) -> str:
    """Numeric counts as a tabela (IBGE: no side borders or row rules)."""
    heading = " & ".join(r"\textbf{" + header + "}" for header in headers) + r" \\ \hline"
    return "\n".join([
        r"\ifdefined\TCCCountTableBox\else\newsavebox{\TCCCountTableBox}\fi",
        r"\sbox{\TCCCountTableBox}{\fontsize{10}{12}\selectfont\setlength{\tabcolsep}{6pt}%",
        r"\begin{tabular}{" + widths + r"}\hline",
        heading,
        *[" & ".join(row) + r" \\" for row in rows],
        r"\hline\end{tabular}}",
        r"\begin{table}[H]\centering",
        r"\begin{minipage}{\wd\TCCCountTableBox}",
        r"\caption{" + caption + r"}\label{" + label + "}",
        r"\usebox{\TCCCountTableBox}",
        r"\fonte{Elaborado pelo autor (2026).}",
        r"\end{minipage}\end{table}", "",
    ])


def build_outputs(root: Path = ROOT) -> dict[str, str]:
    studies = study_rows(root)
    codes = code_by_key(root)
    missing_codes = sorted({row["study_key"] for row in studies} - codes.keys())
    if missing_codes:
        raise ValueError(f"Study synthesis contains unregistered study keys: {missing_codes}")
    studies = sorted(studies, key=lambda row: codes[row["study_key"]])
    widths = "|" + "|".join(r">{\raggedright\arraybackslash}p{" + width + "cm}"
                             for width in ("2.8", "3.3", "4.1", "4.5")) + "|"
    first = [[rf"\estudocite{{{row['study_key']}}}", tex(row["purpose"]),
              tex(row["technique"]), tex(row["level"].rstrip(".") + "; " + row["sample"])] for row in studies]
    second = [[rf"\estudocite{{{row['study_key']}}}", tex(row["target"]),
               tex(row["validation"].rstrip(".") + " (" + row["source"] + ")."), tex(row["metric"])] for row in studies]
    text = longtable("Finalidade, técnica e população dos estudos incluídos.", "qua:sintese-tipologia", widths,
                     ["Estudo", "Finalidade principal", "Família de técnica", "Nível e n (unidade)"], first)
    text += longtable("Alvos, validação e métricas dos estudos incluídos.", "qua:sintese-validacao", widths,
                      ["Estudo", "Alvo", "Validação e fonte", "Métrica ou resultado reportado"], second)
    frequencies = Counter(row["purpose"] for row in studies)
    frequency_rows = [
        f"{tex(purpose)} & {count}" + r" \\" for purpose, count in frequencies.items()
    ]
    text += "\n".join([
        r"\newsavebox{\TCCFrequencyTableBox}",
        r"\sbox{\TCCFrequencyTableBox}{%",
        r"\begin{tabular}{>{\raggedright\arraybackslash}p{10.2cm}r}\hline\textbf{Finalidade} & \textbf{Estudos (n)} \\ \hline",
        *frequency_rows,
        rf"\hline\textbf{{Total}} & {len(studies)} \\ \hline\end{{tabular}}}}",
        r"\begin{table}[H]\centering",
        r"\begin{minipage}{\wd\TCCFrequencyTableBox}",
        rf"\caption{{Frequência da finalidade principal no corpus de {len(studies)} estudos.}}\label{{tab:tipologia-frequencias}}",
        r"\usebox{\TCCFrequencyTableBox}",
        r"\fonte{Elaborado pelo autor (2026).}",
        r"\end{minipage}\end{table}", "",
    ])
    count_rows = []
    for group, criteria in mmat_counts(root).items():
        group_name = "Triagem (14 estudos com texto recuperado)" if group == "screening" else GROUPS[group]
        for criterion, values in criteria.items():
            count_rows.append([tex(group_name), criterion.upper(),
                               *[str(values.get(answer, 0)) for answer in ("Y", "N", "CT")],
                               str(sum(values.values()))])
    counts_tex = count_table(
        "Respostas MMAT por critério e categoria de desenho.",
        "tab:mmat-contagens",
        "p{6.3cm}crrrr",
        ["Categoria", "Critério", "Y", "N", "CT", "n"],
        count_rows,
    )
    component_rows = [[tex(GROUPS[group]), criterion.upper(),
                       *[str(values.get(answer, 0)) for answer in ("Y", "N", "CT")],
                       str(sum(values.values()))]
                      for group, criteria in component_counts(root).items()
                      for criterion, values in criteria.items()]
    counts_tex += count_table(
        "Contagens por componente em estudos mistos.",
        "tab:mmat-contagens-componentes",
        "p{6.3cm}crrrr",
        ["Categoria do componente", "Critério", "Y", "N", "CT", "n"],
        component_rows,
    )
    return {"research/exports/references/study_synthesis_tcc.tex": text,
            "research/exports/references/mmat_counts_tcc.tex": counts_tex}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    stale = []
    for relative, text in build_outputs().items():
        path = ROOT / relative
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(relative)
        else:
            path.write_text(text, encoding="utf-8", newline="\n")
    if stale:
        print("Stale content tables: " + ", ".join(stale))
        return 1
    print("Content synthesis tables match the corpus and MMAT responses.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
