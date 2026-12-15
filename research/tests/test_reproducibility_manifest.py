"""Validate the committed representation of the current review snapshot."""

from __future__ import annotations

import json
import re
from pathlib import Path

from src.analysis.reports import ReportGenerator
from src.analysis.mmat_current import validate_current_artifacts
from src.validation.reproducibility import _sha256 as _artifact_sha256


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
MANIFEST_PATH = (
    REPOSITORY_ROOT
    / "research"
    / "exports"
    / "reports"
    / "reproducibility_manifest.json"
)


def _manifest() -> dict:
    assert MANIFEST_PATH.exists(), f"Missing manifest: {MANIFEST_PATH}"
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def test_reproducibility_hash_is_stable_across_text_line_endings(tmp_path: Path) -> None:
    windows_text = tmp_path / "windows.csv"
    unix_text = tmp_path / "unix.csv"
    windows_text.write_bytes(b"study_id,status\r\n1,Y\r\n")
    unix_text.write_bytes(b"study_id,status\n1,Y\n")

    assert _artifact_sha256(windows_text) == _artifact_sha256(unix_text)


def test_manifest_describes_current_snapshot_without_sqlite() -> None:
    manifest = _manifest()
    snapshot = manifest["snapshot"]
    counts = snapshot["counts"]

    assert manifest["schema_version"] == "1.3"
    assert manifest["scope_updated_at"] == "2026-10-20"
    assert manifest["database"]["versioned"] is False
    assert manifest["operational_database_snapshot"]["status"] == "diagnostic_only"
    assert manifest["operational_database_snapshot"]["authoritative_snapshot"] == "snapshot"
    assert manifest["operational_database_snapshot"]["available"] is False
    assert "not the current PRISMA baseline" in manifest["operational_database_snapshot"]["interpretation"]
    assert manifest["protocol"] == {
        "status": "historical_selection_threshold_unchanged",
        "year_min": 2015,
        "year_max": 2026,
        "cutoff_date": "2026-08-31",
        "languages": ["en", "pt"],
        "abstract_required": False,
        "legacy_selector_relevance_threshold": 4.0,
        "selection_status_record": "SELECTION-STATUS-2026-11-03",
        "selection_status": "historical_snapshot_unchanged",
        "selection_flow_status": "historical_snapshot_reconciled",
        "relevance_score_role": "historical_cutoff",
        "canonical_query_count": 72,
        "query_generator": "research/src/search_terms.py",
        "sources": ["semantic_scholar", "openalex", "crossref", "core"],
        "source_count": 4,
        "max_results_per_query": 50,
        "max_results_per_query_source": "research/src/pipeline/run.py: collect_data(limit_per_query)",
        "interpretation": (
            "The selector retains the 4.0 cutoff recorded in legacy_selector_relevance_threshold. "
            "This version reports the 15-study historical selection without a new selection run "
            "or additional studies. External API responses, "
            "cache state and metadata may change; they do not replace the current versioned snapshot exports."
        ),
    }
    assert counts["total_records"] == 11904
    assert counts["versioned_rows"] == 11875
    assert snapshot["selection_flow_status"] == "historical_snapshot_reconciled"
    retrieval = snapshot["counts"]["current_source_retrieval"]
    assert retrieval["reports_sought"] == 17
    assert retrieval["reports_not_retrieved"] == 2
    assert retrieval["reports_assessed_at_full_text"] == 15
    assert retrieval["full_text_exclusions"] == 1
    assert retrieval["full_text_excluded_study_key"] == "Imperatrice2025_6921"
    assert retrieval["recovered_empirical_reports"] == 14
    assert retrieval["historical_empirical_selection"] == 15
    assert retrieval["historical_empirical_without_verifiable_copy"] == 1
    assert counts["selection_stage_counts"] == {
        "screening": 9393,
        "prioritization": 2464,
        "abstract_screening": 1,
        "not_retrieved": 2,
        "eligibility": 1,
        "included": 14,
    }
    assert counts["prisma"] == {
        "identification": 11904,
        "duplicates_removed": 29,
        "screening": 11875,
        "screening_excluded": 9393,
        "prioritization": 2482,
        "prioritization_excluded": 2464,
        "shortlisted": 18,
        "abstract_screening_excluded": 1,
        "reports_sought": 17,
        "reports_not_retrieved": 2,
        "eligibility": 15,
        "eligibility_excluded": 1,
        "included": 14,
    }
    assert snapshot["included_ids"] == [  # 3 (Sokkhey) removed 2026-12-08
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
    ]
    assert snapshot["scope_record_status_counts"] == {
        "awaiting_full_text": 2,
        "context_only": 1,
        "included_empirical_core": 14,
        "protocol_context_only": 1,
    }
    assert snapshot["candidate_audit"]["operational_candidates"] == 23
    assert snapshot["candidate_audit"]["manual_overrides_recorded"] == 7
    assert snapshot["candidate_audit"]["metadata_corrections_recorded"] == 1
    assert snapshot["candidate_audit"]["current_included"] == 14  # Sokkhey removed 2026-12-08
    assert snapshot["candidate_audit"]["shortlisted_records"] == 18
    interpretation = snapshot["candidate_audit"]["interpretation"]
    assert "14 empirical studies" in interpretation
    assert "2 historical full-text reports not retrieved" in interpretation
    assert "four full-text reports not retrieved" not in interpretation
    assert "false_positives_removed" not in snapshot["candidate_audit"]

    assert "18 records in the preliminary list" in manifest["bibliography"]["separation_rule"]
    assert "14 are analysed; the original selection under the 4.0 cutoff had 15" in manifest["bibliography"]["separation_rule"]
    appraisal = manifest["methodological_appraisal"]["interpretation"]
    assert "S1/S2 screening for 14 studies and category-specific appraisal for 14" in appraisal
    assert "category-specific appraisal for 14" in appraisal
    assert "three screened studies await design adjudication" not in appraisal
    assert "Sokkhey, without a verifiable full-text copy, was removed from the analysed selection after the defense (2026-12-08) and has no MMAT appraisal" in appraisal
    assert "Zeng is outside the selection and has no MMAT appraisal" in appraisal
    assert "Rafael Zanin" not in appraisal
    assert "Manassés Ribeiro" not in appraisal
    assert "14 records are analysed" in appraisal
    assert "study E07 a category-3 route" in appraisal
    assert "study E07 a category-2 route" not in appraisal
    assert "Studies E13 and E14 use an operational category-3 route" in appraisal  # renumbered after Sokkhey removal
    assert "study E05 an adapted category-4 route" in appraisal
    assert "recorded appraisals remain preliminary" not in appraisal
    assert "historical and is not presented as the final corpus" in interpretation
    assert "11 studies" not in appraisal

    mmat_limitation = next(
        item
        for item in manifest["reproduction"]["limitations"]
        if "empirical MMAT screening denominator" in item
    )
    assert "15" in mmat_limitation
    assert "15" in mmat_limitation
    assert "2 reports without a verifiable copy" in mmat_limitation
    assert "Sokkhey remains in the original selection without MMAT appraisal" in mmat_limitation
    assert "Study E05 is one thesis/report" in mmat_limitation
    assert "Zeng is outside the historical selection" in mmat_limitation
    assert "four shortlisted reports were not retrieved" not in mmat_limitation
    assert len(snapshot["manual_overrides"]) == 7
    override_ledger = snapshot["manual_override_adjudication"]
    assert override_ledger["row_count"] == 7
    assert override_ledger["study_ids"] == [14, 15, 6915, 6919, 6922, 6925, 6926]
    assert override_ledger["adjudication_status_counts"] == {
        "proposed_pending_supervisor": 3,
        "requires_full_text_adjudication": 4,
    }
    evidence_matrix = snapshot["manual_override_evidence_matrix"]
    assert evidence_matrix["row_count"] == 7
    assert evidence_matrix["study_ids"] == [14, 15, 6915, 6919, 6922, 6925, 6926]
    assert evidence_matrix["adjudication_status_counts"] == {
        "proposed_pending_supervisor": 4,
        "requires_full_text_adjudication": 3,
    }
    audit = snapshot["deduplication_audit"]
    assert audit["raw_rows"] == 11904
    assert audit["operationally_flagged_rows"] == 0
    assert audit["deterministic_identity_duplicate_rows"] == 27
    assert audit["adjudicated_same_report_duplicate_rows"] == 2
    assert audit["deterministic_identity_duplicate_rows_by_identifier"] == {
        "doi": 25,
        "url": 2,
        "persisted_flag": 0,
    }
    assert audit["confirmed_semantic_duplicates"] == 0
    assert audit["doi"]["repeated_groups"] == 25
    assert audit["doi"]["excess_rows"] == 25
    assert audit["url"]["repeated_groups"] == 2
    assert audit["url"]["excess_rows"] == 2
    assert audit["title"]["excess_rows"] == 257
    assert audit["title_only"]["repeated_groups"] == 154
    assert audit["title_only"]["repeated_rows"] == 386
    assert audit["title_only"]["excess_rows"] == 232


def test_manifest_hashes_and_bibliography_scope_are_current() -> None:
    manifest = _manifest()

    current_mmat = manifest["methodological_appraisal"]["current_mmat_qa"]
    assert current_mmat["final_ready"] is False
    assert current_mmat["source_or_period_hold_ids"] == []
    assert current_mmat["current_denominator"] == 14
    assert current_mmat["criterion_rows"] == 14
    assert current_mmat["category_pending_ids"] == []
    assert current_mmat["included_empirical_study_ids"][-1] == 6920
    assert current_mmat["mmat_unit_hold_ids"] == []
    assert current_mmat["primary_text_reviewed_rows"] == 14
    assert current_mmat["evidence_levels"]["primary_full_text_reviewed_externally"] == 14
    assert current_mmat["evidence_levels"]["historical_appraisal_source_unavailable"] == 0
    assert current_mmat["evidence_levels"]["abstract_and_metadata_only"] == 0
    assert current_mmat["record_evidence_levels"]["primary_full_text_reviewed_externally"] == 14
    assert current_mmat["record_evidence_levels"]["historical_appraisal_source_unavailable"] == 0
    assert current_mmat["record_evidence_levels"].get("source_unavailable_not_appraised", 0) == 0  # Sokkhey removed 2026-12-08
    assert current_mmat["record_evidence_levels"]["abstract_and_metadata_only"] == 0
    assert current_mmat["record_evidence_levels"]["primary_full_text_scope_exclusion"] == 1
    assert current_mmat["record_evidence_levels"]["pending_full_text_not_appraised"] == 2  # Sokkhey and Zeng

    assert manifest["artifact_scope"] == "research_snapshot"
    for artifact in manifest["artifacts"]:
        relative_path = artifact["path"]
        assert not relative_path.lower().endswith((".sqlite", ".db"))
        path = REPOSITORY_ROOT / relative_path
        assert path.exists(), f"Missing manifest artifact: {relative_path}"
        assert _artifact_sha256(path) == artifact["sha256"], (
            f"Hash drift detected for {relative_path}; regenerate the manifest"
        )

    bibliography = manifest["bibliography"]
    assert bibliography["pipeline_derived_studies"].endswith("included_papers.bib")
    assert bibliography["complete_tcc_bibliography"] == [
        "results/tcc/referencias.bib",
        "results/tcc/referencias_pedagogicas.bib",
    ]
    assert "14 are analysed; the original selection under the 4.0 cutoff had 15" in bibliography["separation_rule"]
    artifact_paths = {artifact["path"] for artifact in manifest["artifacts"]}
    assert "research/data/mmat_assessments.csv" in artifact_paths
    assert "research/data/protocol_execution_2025.json" in artifact_paths
    assert "research/data/manual_override_evidence_matrix.csv" in artifact_paths
    assert "research/data/adjudicated_record_corrections.csv" in artifact_paths

    companion_paths = {
        document["path"] for document in manifest["companion_documents"]
    }
    assert companion_paths == {
        "docs/RECONCILIACAO-POPULACAO-ADJUDICADA-2026-09-03.md",
        "docs/RECONCILIACAO-BASELINE-2026-08-31.md",
        "results/tcc/referencias.bib",
        "results/tcc/referencias_pedagogicas.bib",
        "research/data/reference_audit.csv",
        "results/tcc/main.pdf",
    }
    assert not artifact_paths.intersection(companion_paths)
    assert all(
        document["owner"] in {"documentation PR", "manuscript PR", "manuscript PR and LaTeX CI"}
        for document in manifest["companion_documents"]
    )


def test_manifest_appraisal_summary_matches_the_current_ledger() -> None:
    assert _manifest()["methodological_appraisal"]["current_mmat_qa"] == (
        validate_current_artifacts()
    )


def test_summary_json_export_does_not_replace_audited_html(tmp_path: Path) -> None:
    generator = ReportGenerator(output_dir=tmp_path / "reports")
    report_data = {
        "title": "Relatório",
        "subtitle": "Snapshot atual",
        "generated_at": "31/08/2026 00:00",
        "statistics": {
            "total_papers": 10,
            "prisma": {
                "identification": 10,
                "screening": 10,
                "screening_excluded": 8,
                "eligibility": 2,
                "eligibility_excluded": 1,
                "included": 1,
            },
            "stage_percentages": {"included_of_identification": 10.0},
            "deduplication_audit": {
                "doi": {"repeated_groups": 1, "repeated_rows": 2, "excess_rows": 1},
                "url": {"repeated_groups": 0, "repeated_rows": 0, "excess_rows": 0},
                "title": {"repeated_groups": 0, "repeated_rows": 0, "excess_rows": 0},
                "operationally_flagged_rows": 0,
                "confirmed_semantic_duplicates": 0,
            },
        },
        "charts": [],
        "config": {},
        "included_list": [],
        "fulltext_stats": None,
    }

    generator._generate_html_report(report_data)
    generator._generate_json_summary(report_data)
    html = (tmp_path / "reports" / "summary_report.html").read_text(encoding="utf-8")

    assert not html.endswith("\n\n")
    assert "Percentuais das etapas operacionais" in html
    assert "Auditoria de identidade bibliográfica" in html
    assert "Contexto histórico da deduplicação" in html
    assert "2.517 duplicatas removidas" in html
    assert "Excluídos na priorização operacional" in html
    assert "não equivale à elegibilidade em texto completo" in html
    assert "Elegibilidade" not in html


def test_published_summary_images_use_paths_relative_to_the_report() -> None:
    report_path = REPOSITORY_ROOT / "research" / "exports" / "reports" / "summary_report.html"
    html = report_path.read_text(encoding="utf-8")
    image_sources = re.findall(r'<img src="(\.\./visualizations/[^\"]+)"', html)

    assert len(image_sources) == 7  # below_cutoff_exploration (item 3.5)
    assert all(source.startswith("../visualizations/") for source in image_sources)
    assert all(
        (report_path.parent / source).resolve().exists() for source in image_sources
    )
    assert "Score médio operacional" in html
    assert "não é qualidade metodológica" in html
    assert "Registros do estágio operacional" in html
    assert "Percentuais das etapas operacionais" in html
    assert "não corresponde ao diagrama PRISMA 2020 completo" in html
    assert "Excluídos na elegibilidade / elegibilidade" not in html
    assert "Estruturado conforme as diretrizes PRISMA 2020" not in html
    assert "27 remoções por identidade DOI/URL" in html
    assert "2 relatórios repetidos confirmados manualmente" in html
    assert "(29 no total)" in html
    assert re.search(r"Snapshot do export operacional: \d{2}/\d{2}/\d{4}", html)
    assert "Gerado em:" not in html
    assert "Data de Geração:" not in html
    assert "Não avançaram na priorização histórica" in html
    assert re.search(
        r"corte de priorização 4,0 e a\s+seleção histórica de 15 estudos permanecem inalterados",
        html,
        re.IGNORECASE,
    )
    assert "textos integrais adicionais solicitados serão avaliados" not in html
    assert "emenda aprovada" not in html
    assert "priorização por metadados e resumos não equivale à elegibilidade" in html
    assert "Excluídos pelo limiar / registros priorizados" not in html


def test_public_pages_do_not_present_operational_scope_as_final_results() -> None:
    root_html = (REPOSITORY_ROOT / "index.html").read_text(encoding="utf-8")
    tcc_html = (REPOSITORY_ROOT / "results" / "tcc" / "index.html").read_text(
        encoding="utf-8"
    )

    assert "15/15 tests passing" not in root_html
    assert "MMAT: 14 estudos com texto recuperado conferidos pelo autor" in root_html
    assert "Sokkhey foi retirado sem apreciação MMAT" in root_html
    assert "98 respostas" not in root_html
    assert "95 foram mantidas" not in root_html
    assert "3 alteradas" not in root_html
    assert "Seleção original" in root_html
    assert "O corte 4,0 permanece inalterado" in root_html
    assert "emenda aprovada" not in root_html
    assert "na priorização histórica" in root_html
    assert "encaminhados à elegibilidade" not in root_html
    assert "A seleção original reunia 15 estudos empíricos sob o corte 4,0; os 14 com texto recuperado compõem o conjunto analisado" in tcc_html
    assert "conferida pelo autor, abrange os 14 estudos com texto recuperado" in tcc_html.lower()
    assert "A aplicação funcional e a validação experimental estão fora do escopo" in tcc_html
    mmat_html = (REPOSITORY_ROOT / "research" / "exports" / "analysis" / "mmat_current.html").read_text(
        encoding="utf-8"
    )
    assert "nota global" in mmat_html.lower()
    assert "11.904" not in tcc_html
