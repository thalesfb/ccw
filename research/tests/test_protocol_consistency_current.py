"""Regression tests for the current protocol rather than the historical corpus.

PR #23 contained useful protocol checks, but its expectations were tied to the
17-study historical snapshot.  These tests preserve the valid intent of those
checks while asserting the adjudicated 18-study snapshot and the corrected token
boundaries in the selector/scoring implementation.
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

from src.processing.scoring import extract_techniques
from src.processing.selection import PRISMASelector
from src.search_terms import generate_search_queries


RESEARCH_ROOT = Path(__file__).resolve().parents[1]
SUMMARY_PATH = RESEARCH_ROOT / "exports" / "reports" / "summary.json"
PAPERS_PATH = RESEARCH_ROOT / "exports" / "analysis" / "papers.csv"
PROTOCOL_PATH = RESEARCH_ROOT / "data" / "current_eligibility_protocol.csv"
SYNTHESIS_SCOPE_PATH = RESEARCH_ROOT / "data" / "current_synthesis_scope.csv"
PRISMA_RECONCILIATION_PATH = RESEARCH_ROOT / "data" / "prisma_population_reconciliation.csv"
SELECTION_STATUS_PATH = RESEARCH_ROOT / "data" / "selection_status_current.json"
REFERENCE_AUDIT_PATH = RESEARCH_ROOT / "data" / "reference_audit.csv"
TCC_REVIEW_PATH = RESEARCH_ROOT.parent / "results" / "tcc" / "conteudo" / "resultadosesperados.tex"


def test_canonical_search_strategy_remains_72_queries() -> None:
    queries = generate_search_queries()

    assert len(queries) == 72
    assert len([query for query in queries if query.startswith(("mathematics ", "math "))]) == 48
    assert len([query for query in queries if query.startswith("matemática ")]) == 24


def test_operational_threshold_includes_four_and_excludes_values_below_it() -> None:
    import pandas as pd

    frame = pd.DataFrame({
        "selection_stage": ["screening"] * 3,
        "status": ["reviewed"] * 3,
        "relevance_score": [3.99, 4.0, 4.01],
    })
    result = PRISMASelector().eligibility_phase(frame, min_relevance_score=4.0)
    assert result["status"].tolist() == ["excluded", "reviewed", "reviewed"]
    assert result.loc[0, "exclusion_reason"] == "low_relevance_score"


def test_ai_token_does_not_match_substrings_inside_ordinary_words() -> None:
    selector = PRISMASelector()
    false_positive_texts = [
        "This study aims to examine formative assessment in mathematics.",
        "Teacher training supports mathematics assessment in rural schools.",
        "Ghanaian students studied geometry with cooperative learning.",
    ]

    for abstract in false_positive_texts:
        meets, criteria = selector.apply_inclusion_criteria(
            {"title": "Mathematics education study", "abstract": abstract, "year": 2024}
        )
        assert "computational_techniques" not in criteria
        assert meets is False
        assert "machine_learning" not in extract_techniques(abstract)

    explicit_ai = "Artificial intelligence and machine learning for mathematics education."
    meets, criteria = selector.apply_inclusion_criteria(
        {"title": "Mathematics education", "abstract": explicit_ai, "year": 2024}
    )
    assert "computational_techniques" in criteria
    assert meets is True
    assert "machine_learning" in extract_techniques(explicit_ai)


def test_current_summary_preserves_full_prisma_flow_and_nonzero_identity_audit() -> None:
    summary = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    prisma = summary["statistics"]["prisma"]

    assert prisma["identification"] == 11904
    assert prisma["duplicates_removed"] == 29
    assert prisma["screening"] == 11875
    assert prisma["screening_excluded"] == 9393
    assert prisma["prioritization"] == 2482
    assert prisma["prioritization_excluded"] == 2464
    assert prisma["shortlisted"] == 18
    assert prisma["abstract_screening_excluded"] == 1
    assert prisma["reports_sought"] == 17
    assert prisma["reports_not_retrieved"] == 2
    assert prisma["eligibility"] == 15
    assert prisma["eligibility_excluded"] == 1
    assert prisma["included"] == 14
    retrieval = prisma["current_source_retrieval"]
    assert retrieval["reports_sought"] == 17
    assert retrieval["reports_not_retrieved"] == 2
    assert retrieval["reports_assessed_at_full_text"] == 15
    assert retrieval["full_text_exclusions"] == 1
    assert retrieval["full_text_excluded_study_key"] == "Imperatrice2025_6921"
    assert retrieval["recovered_empirical_reports"] == 14
    assert retrieval["historical_empirical_selection"] == 15
    assert retrieval["historical_empirical_without_verifiable_copy"] == 1
    assert prisma["stage_percentages"] == {
        "screening_excluded_of_identification": 78.91,
        "screening_advanced_of_identification": 20.85,
        "screening_excluded_of_screened_records": 79.1,
        "prioritization_passed_of_screened_records": 20.9,
        "prioritization_excluded_of_prioritization": 99.27,
        "shortlisted_of_prioritization": 0.73,
        "abstract_screening_excluded_of_shortlist": 5.56,
        "reports_not_retrieved_of_reports_sought": 11.76,
        "full_text_excluded_of_assessed": 6.67,
        "included_of_assessed": 93.33,
        "eligibility_excluded_of_eligibility": 6.67,
        "included_of_eligibility": 93.33,
        "included_of_identification": 0.12,
    }
    assert prisma["deduplication_audit"]["doi"]["excess_rows"] == 25
    assert prisma["deduplication_audit"]["url"]["excess_rows"] == 2
    assert prisma["deduplication_audit"]["deterministic_identity_duplicate_rows"] == 27
    assert prisma["deduplication_audit"]["adjudicated_same_report_duplicate_rows"] == 2
    assert prisma["deduplication_audit"]["confirmed_semantic_duplicates"] == 0


def test_prisma_reconciliation_preserves_historical_and_current_mmat_denominators() -> None:
    with PRISMA_RECONCILIATION_PATH.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    flow = {
        row["metric"]: int(row["value"])
        for row in rows
        if row["snapshot_date"] == "2026-10-14"
    }
    historical_mmat = {
        row["metric"]: int(row["value"])
        for row in rows
        if row["snapshot_date"] == "2026-10-14"
    }
    current_mmat = {
        row["metric"]: int(row["value"])
        for row in rows
        if row["snapshot_date"] == "2026-11-07"
    }

    assert flow["reports_sought"] == 17
    assert flow["reports_not_retrieved"] == 1
    assert flow["reports_assessed_at_full_text"] == 16
    assert flow["full_text_scope_exclusions"] == 1
    assert flow["empirical_studies_included"] == 15
    assert historical_mmat["empirical_studies_included"] == 15
    assert historical_mmat["current_mmat_empirical_denominator"] == 14
    assert current_mmat["current_mmat_empirical_denominator"] == 15


def test_latest_prisma_reconciliation_describes_the_unchanged_current_selection() -> None:
    with PRISMA_RECONCILIATION_PATH.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    latest = [row for row in rows if row["snapshot_date"] == "2026-10-31"]
    amendment = json.loads(SELECTION_STATUS_PATH.read_text(encoding="utf-8"))

    assert len(latest) == 10
    assert {
        row["status"] for row in latest
    } == {"historical_snapshot_reconciled"}
    assert amendment["data_reconciliation"]["flow_status"] == (
        "historical_snapshot_reconciled"
    )
    assert amendment["data_reconciliation"]["selection_reapplied"] is False
    interpretation = amendment["data_reconciliation"]["interpretation"]
    assert "duplicate reports are removed before screening" in interpretation
    assert "do not change the 15-study historical selection or the 4.0 cutoff" in interpretation
    assert "No new studies or selection rerun are incorporated" in interpretation
    current_retrieval = {
        row["metric"]: int(row["value"])
        for row in rows
        if row["snapshot_date"] == "2026-11-06"
    }
    assert current_retrieval == {
        "current_reports_sought": 17,
        "current_reports_not_retrieved": 2,
        "current_reports_assessed_at_full_text": 15,
        "current_full_text_exclusions": 1,
        "current_recovered_empirical_reports": 14,
        "historical_empirical_selection": 15,
    }


def test_current_export_has_exactly_the_adjudicated_empirical_core_ids() -> None:
    with PAPERS_PATH.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    included_ids = {
        int(row["id"])
        for row in rows
        if row.get("selection_stage") == "included"
    }

    assert included_ids == {
        1,
        2,
        4,
        5,
        6,
        7,
        8,
        10,
        14,
        6915,
        6916,
        6917,
        6919,
        6920,
    }


def test_current_evidence_ledgers_have_consistent_csv_rows() -> None:
    for path in (SYNTHESIS_SCOPE_PATH, REFERENCE_AUDIT_PATH):
        with path.open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.reader(handle))

        assert rows
        expected_width = len(rows[0])
        malformed_rows = [index for index, row in enumerate(rows[1:], start=2) if len(row) != expected_width]
        assert malformed_rows == [], f"{path.name} has malformed CSV rows: {malformed_rows}"


def test_current_eligibility_protocol_makes_adjudication_gates_explicit() -> None:
    with PROTOCOL_PATH.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))

    assert {row["criterion_id"] for row in rows} == {
        "domain_centrality",
        "computational_centrality",
        "empirical_completion",
        "mathematics_outcome_specificity",
        "publication_and_source",
    }
    assert all(row["if_unresolved"] == "hold" for row in rows)
    assert all(row["evidence_required"] for row in rows)


def test_selection_status_records_only_the_unchanged_current_execution() -> None:
    amendment = json.loads(SELECTION_STATUS_PATH.read_text(encoding="utf-8"))
    assert amendment["record_id"] == "SELECTION-STATUS-2026-11-03"
    assert amendment["status"] == "historical_snapshot_unchanged"
    assert amendment["current_relevance_threshold"] == 4.0
    assert amendment["eligibility_criteria_changed"] is False
    assert amendment["scope_refinement_adopted"] is False
    assert amendment["search_reprocessed"] is False
    assert "not used only to order reading" in amendment["applied_rule"]
    assert "proposed_rule" not in amendment
    assert "conditions_before_any_change" not in amendment

    census = amendment["rationale"]["census_3_75_to_3_95"]
    assert census["examined"] == 45
    assert census["eligible"] == 13
    assert census["ineligible"] + census["uncertain"] + census["not_retrieved"] == 32

    directed = amendment["rationale"]["directed_3_50_to_3_74"]
    assert directed["examined"] == 54
    assert directed["eligible"] == 29
    assert "not representative" in directed["method"]

    sample = amendment["rationale"]["stratified_random_3_00_to_3_49"]
    assert sample["seed"] == 20261030
    assert sample["examined"] == 30
    assert sample["eligible"] == 5
    assert sample["conservative_95_percent_interval_for_eligible_records"] == [13, 356]


def test_tcc_review_table_distinguishes_all_shortlisted_records_by_stage() -> None:
    manuscript = TCC_REVIEW_PATH.read_text(encoding="utf-8")
    table = manuscript.split(r"\begin{longtable}", maxsplit=1)[1].split(
        r"\end{longtable}", maxsplit=1
    )[0]
    reference_keys = set(re.findall(r"\\citeonline\{([^}]+)\}", table))

    assert len(reference_keys) == 18
    for reference_key in {
        "Implementation2025_000",
        "Math2021_001",
        "He2025_6915",
        "Villegas2025_6916",
        "Multimodels2020_002",
        "Analysis2022_003",
        "Ozseven2026_6917",
        "Design2025_004",
        "Innovative2023_005",
        "Identifying2017_006",
        "Machine2019_007",
        "Computational2017_008",
        "Machine2024_009",
        "UniversityMathematics2026_6919",
        "Echeveria2025_6920",
        "Enhancing2025_012",
        "Imperatrice2025_6921",
        "Zeng2025_6923",
    }:
        assert reference_key in reference_keys

    pending_rows = [
        line for line in table.splitlines()
        if r"\citeonline{Zeng2025_6923}" in line and "Pendente:" in line
    ]
    assert len(pending_rows) == 1
    assert all("MMAT não aplicado" in line for line in pending_rows)
    assert r"\citeonline{Zeng2025_6923}" in pending_rows[0]
    assert "após resumo" in table.lower()
    assert "excluído da síntese empírica após texto completo" in table.lower()
    assert "não apresentar resultados empíricos concluídos" in table.lower()


def test_manuscript_reports_current_selection_without_promising_new_reading():
    root = RESEARCH_ROOT.parent
    paths = (
        "results/tcc/conteudo/metodologia.tex",
        "results/tcc/conteudo/resultadosesperados.tex",
        "results/tcc/postextuais/apendice.tex",
        "results/tcc/pretextuais/resumo.tex",
    )
    texts = [(root / path).read_text(encoding="utf-8") for path in paths]
    forbidden = (
        r"textos integrais adicionais.{0,100}(?:serão|precederá)",
        r"(?:antes de|precederá).{0,100}decisão sobre mudança",
        r"Additional full texts.{0,100}will be assessed",
        r"esta versão será encaminhada",
    )
    for path, text in zip(paths, texts):
        for pattern in forbidden:
            assert not re.search(pattern, text, re.I), (path, pattern)
    assert "corte de relevância 4,0" in texts[0]
    assert "15 estudos" in texts[0]
    assert "Os registros abaixo do corte não foram avaliados quanto à elegibilidade e podem conter estudos elegíveis" in texts[1]
    assert "14 estudos" in texts[0]
    assert "conferiu as respostas MMAT dos 14 estudos" in texts[0]
    methodology = (root / "results/tcc/conteudo/metodologia.tex").read_text(encoding="utf-8")
    abstract = (root / "results/tcc/pretextuais/resumo.tex").read_text(encoding="utf-8")
    # Committee item 3.7 (2026-12-08): the manuscript must state what AI did and what the
    # author checked, without attributing AI-performed stages to the author.
    assert "foram conduzidas pelo autor com apoio" not in methodology
    assert r"\label{qua:etapas-ia}" in methodology
    assert "Extração dos dados & Feita com IA generativa. & O autor conferiu os dados extraídos nos textos dos 14 estudos." in methodology
    assert "com leitura dos textos completos" not in methodology
    assert "fase do TCC" not in methodology
    assert "A triagem em texto completo e a extração de dados foram feitas com IA generativa." in abstract
    assert "conferiu nos textos a extração de dados e as respostas MMAT" in abstract
    assert "Full-text screening and data extraction were performed with generative AI." in abstract
    assert "checked the data extraction and the MMAT responses against the texts" in abstract
