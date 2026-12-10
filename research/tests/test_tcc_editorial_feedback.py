"""Deterministic editorial regressions, not certification of scientific claims."""

import csv
from datetime import date
import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
TCC = ROOT / "results/tcc"


class EditorialFeedbackTests(unittest.TestCase):
    def test_eligibility_is_continuous_prose_without_losing_document_types(self):
        method = (TCC / "conteudo/metodologia.tex").read_text(encoding="utf-8")
        criteria = method.split(r"\section{Critérios de Seleção}", 1)[1].split(
            r"\section{Processo de Seleção}", 1
        )[0]
        self.assertNotIn(r"\subsection", criteria)
        for phrase in ("teses de doutorado", "dissertações de mestrado", "literatura cinzenta",
                       "editoriais", "comentários", "erratas", "relatórios internos",
                        "Em relação ao planejamento inicial de 2015 a 2025",
                        "31 de agosto de 2026", "inglês", "português"):
            self.assertIn(phrase, criteria)
        self.assertNotIn(r"\begin{enumerate}", criteria)

    def test_each_appendix_has_a_callout_in_the_text_body(self):
        appendix_files = (
            TCC / "postextuais/apendice.tex",
            TCC / "postextuais/ferramentas-ia.tex",
        )
        appendix = "\n".join(path.read_text(encoding="utf-8") for path in appendix_files)
        body = "\n".join(path.read_text(encoding="utf-8") for path in (TCC / "conteudo").glob("*.tex"))
        labels = re.findall(r"\\label\{(apendice:[^}]+)\}", appendix)
        self.assertEqual(
            set(labels),
            {
                "apendice:prisma-checklist",
                "apendice:recuperacao-fontes",
                "apendice:formulario-oe4",
                "apendice:mmat-componentes",
                "apendice:mmat-criterios",
                "apendice:ferramentas-ia",
            },
        )
        for label in labels:
            self.assertIn(rf"\ref{{{label}}}", body, msg=f"{label} has no callout in the text body")

    def test_prisma_crosswalk_distinguishes_title_method_risk_of_bias_and_flow(self):
        appendix = (TCC / "postextuais/apendice.tex").read_text(encoding="utf-8")
        self.assertIn("1 & Título & Localizado:", appendix)
        self.assertIn("11 & Risco de viés — métodos & Não apresentado:", appendix)
        self.assertIn("18 & Risco de viés — resultados & Não apresentado:", appendix)
        self.assertIn(
            "17 relatórios procurados, dois não recuperados, 15 avaliados em texto completo, um excluído e 14 relatórios empíricos recuperados",
            appendix,
        )
        self.assertIn("23a & Interpretação & Parcial:", appendix)
        self.assertIn("duas revisões anteriores", appendix)
        self.assertIn("não equivale à avaliação formal de risco de viés", appendix)

    def test_illustration_captions_precede_images(self):
        review = (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8")
        blocks = re.findall(r"\\begin\{(?:grafico|figure|fluxograma)\}.*?\\end\{(?:grafico|figure|fluxograma)\}", review, re.S)
        self.assertEqual(len(blocks), 2)
        self.assertNotIn(r"\label{fig:below-cutoff}", review)
        self.assertNotIn("below_cutoff_exploration.png", review)
        self.assertIn(r"\begin{fluxograma}[!htb]", review)
        self.assertIn(r"\caption{Seleção dos estudos da revisão sistemática.}", review)
        self.assertNotIn(r"\label{fig:selection-funnel}", review)
        for block in blocks:
            self.assertLess(block.index(r"\caption"), block.index(r"\includegraphics"))

    def test_prototype_presents_requirements_functions_then_their_links(self):
        prototype = (TCC / "conteudo/prototipo.tex").read_text(encoding="utf-8")
        acceptance = (TCC / "conteudo/aceitacao-cenarios.tex").read_text(encoding="utf-8")
        requirements = prototype.index(r"\input{conteudo/rastreabilidade-requisitos}")
        study_support = prototype.index(r"\input{conteudo/estudos-requisitos}")
        functions = prototype.index(r"\input{conteudo/aceitacao-cenarios}")
        self.assertLess(requirements, functions)
        self.assertLess(functions, study_support)
        self.assertLess(
            acceptance.index(r"\subsection{Funções da Especificação}"),
            acceptance.index(r"\subsection{Vínculos e Critérios de Aceitação}"),
        )
        self.assertIn(r"\caption{Funções da especificação conceitual.}", acceptance)
        self.assertIn(r"\label{qua:funcoes-especificacao}", acceptance)
        self.assertNotIn(r"\begin{description}", acceptance)
        for function in ("F01", "F02", "F03", "F04", "F05", "F06", "F07"):
            self.assertIn(function, acceptance)

    def test_mixed_methods_component_table_is_introduced_before_rendering(self):
        review = (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8")
        start = review.index(r"\subsection{Síntese das Respostas por Critério}")
        table_input = review.index(r"\input{../../research/exports/references/mmat_counts_tcc.tex}", start)
        section = review[start:table_input]
        self.assertIn(r"\ref{tab:mmat-contagens}", section)
        self.assertIn(r"\ref{tab:mmat-contagens-componentes}", section)

    def test_defense_readme_uses_confirmed_date_and_general_indirect_citation_has_no_locator(self):
        presentation = " ".join(
            (ROOT / "presentation/README.md").read_text(encoding="utf-8").split()
        )
        self.assertIn("04/12/2026", presentation)
        self.assertNotIn("03/12/2026", presentation)
        self.assertIn("conferência do MMAT pelo autor abrange os 14 estudos com", presentation)
        self.assertNotIn("respostas históricas não revalidadas", presentation)
        self.assertIn("o autor não conferiu separadamente as respostas dos componentes qualitativo e quantitativo", presentation)
        root_readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("95 foram mantidas", root_readme)
        self.assertNotIn("3 alteradas", root_readme)
        self.assertNotIn("98 respostas", root_readme)
        self.assertIn("Sokkhey, sem cópia verificável do texto completo, foi retirado do conjunto analisado sem apreciação MMAT", root_readme)
        slides = (ROOT / "presentation/slides.md").read_text(encoding="utf-8")
        script = (ROOT / "results/tcc/presentation/ROTEIRO_FALAS_TCC.md").read_text(encoding="utf-8")
        self.assertNotIn("3 de 98", slides + script)
        self.assertNotIn("Sokkhey (E10)", slides)  # E10 reassigned after Sokkhey removal
        for text in (slides, script):
            self.assertNotIn("não revalidadas", text)
        self.assertIn("respostas dos componentes qualitativo e quantitativo", slides)
        foundation = (TCC / "conteudo/fundamentacao.tex").read_text(encoding="utf-8")
        self.assertNotIn(r"\citeonline[p.~42--44]{NRC2001}", foundation)
        self.assertIn(r"\citeonline{NRC2001}", foundation)

    def test_public_working_notes_do_not_repeat_internal_counts_or_stale_versions(self):
        paths = (
            ROOT / "PESQUISA.md",
            ROOT / "docs/TCC_REFERENCE_AUDIT.md",
            ROOT / "docs/tcc/AUDITORIA-ESTUDOS-SINTESE.md",
            ROOT / "docs/tcc/ESTADO-ATUAL-TCC.md",
            ROOT / "docs/tcc/MMAT-PAUTA-DE-DECISAO.md",
        )
        forbidden_tallies = ("98 respostas", "95 foram mantidas", "95 respostas", "3 alteradas")
        for path in paths:
            content = path.read_text(encoding="utf-8")
            for tally in forbidden_tallies:
                self.assertNotIn(tally, content, msg=f"{path.relative_to(ROOT)} repeats {tally}")

        research_notes = (ROOT / "PESQUISA.md").read_text(encoding="utf-8")
        reference_audit = (ROOT / "docs/TCC_REFERENCE_AUDIT.md").read_text(encoding="utf-8")
        self.assertIn("Cochrane Handbook v6.5 (2024)", research_notes)
        self.assertIn("Cochrane Handbook na versão 6.5 (2024)", reference_audit)
        self.assertIn("SAEB 2021 (Inep, 2024)", research_notes)
        self.assertIn("artigo 20231524 e páginas 1–16 foram conferidos", reference_audit)
        self.assertNotIn("Funciona como CLAUDE.md", research_notes)
        self.assertNotIn("decidir se o Cochrane Handbook historicamente citado deve permanecer em 6.4", reference_audit)
        self.assertNotIn("ano/volume/número devem ser confirmados", reference_audit)
        self.assertIn("S1 recebeu Y em todos e S2 recebeu 13 Y e 1 CT", reference_audit)
        self.assertNotIn("S1=Y nos 15", reference_audit)
        self.assertNotIn("S2=Y em 14 e CT em um", reference_audit)

        historical_review = (ROOT / "docs/tcc/MMAT-REVISAO-2026-10-28.md").read_text(encoding="utf-8")
        self.assertNotIn("duas avaliações humanas independentes", historical_review)
        self.assertNotIn("conferência humana e a adjudicação continuam pendentes", historical_review)
        synthesis_audit = " ".join(
            (ROOT / "docs/tcc/AUDITORIA-ESTUDOS-SINTESE.md").read_text(encoding="utf-8").split()
        )
        self.assertNotIn("apreciação independente humana", synthesis_audit)
        self.assertIn("Esta verificação é limitada às afirmações listadas", synthesis_audit)

    def test_limitations_are_tied_to_consulted_studies_and_bounded(self):
        review = (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8")
        limitations = review.split(r"\section{Limitações e Contribuições da Revisão}", 1)[1]
        for citation in (
            r"\citeonline{He2025_6915}",
            r"\citeonline{Villegas2025_6916}",
            r"\citeonline{Enhancing2025_012}",
            r"\citeonline{Echeveria2025_6920}",
        ):
            self.assertIn(citation, limitations)
        self.assertIn("Os 14 estudos analisados vêm da seleção pelo corte de relevância 4,0", review)
        self.assertIn("A inclusão no corpus não comprova leitura integral dos textos, figuras e apêndices", limitations)
        self.assertNotIn("núcleo empírico", limitations)
        self.assertIn(r"O texto integral de \citeonline{Zeng2025_6923} não foi recuperado", limitations)
        gaps = review.split(r"\section{Tendências e Lacunas}", 1)[1].split(
            r"\section{Limitações e Contribuições da Revisão}", 1
        )[0]
        self.assertIn("sem estimativa de frequência ou atribuição de ausência a toda a literatura", gaps)
        self.assertNotIn("aparecem menos desenvolvidas", gaps + limitations)

        slides = (ROOT / "presentation/slides.md").read_text(encoding="utf-8")
        gap_slide = slides.split('<div class="slide-kicker">18 / EVIDÊNCIAS E LIMITES</div>', 1)[1].split(
            'class: content-slide tcc-specification-slide', 1
        )[0]
        self.assertIn("He et al. (2025)", gap_slide)
        self.assertIn("Nyantah et al. (2025)", gap_slide)
        self.assertIn("Dois exemplos dos textos recuperados; ilustram limites, não sua frequência no corpus.", gap_slide)
        self.assertNotIn("Villegas-Ch et al. (2025)", gap_slide)
        self.assertNotIn("Echeveria et al. (2025)", gap_slide)
        self.assertNotIn("um único revisor", gap_slide)
        self.assertNotIn("dupla avaliação independente", gap_slide)
        self.assertIn("sem estimativa de prevalência", gap_slide)
        self.assertNotIn("pp. 1, 14, 22", gap_slide)
        manuscript = (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8")
        self.assertIn(r"\citeonline{Villegas2025_6916}", manuscript)
        self.assertNotIn(r"\\citeonline", manuscript)

    def test_temporal_and_sample_frames_are_reported_without_false_reconciliation(self):
        review = (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8")
        gaps = review.split(r"\section{Limitações e Contribuições da Revisão}", 1)[1]
        self.assertIn("um semestre acadêmico", gaps)
        self.assertIn("período experimental de seis semanas", gaps)
        self.assertIn("subanálise de programação", gaps)
        self.assertIn("oitava semana", gaps)
        self.assertIn("não reconcilia essas janelas temporais", gaps)
        self.assertNotIn("os resultados se estendem até a oitava semana", gaps)
        self.assertIn("2023--2024", gaps)
        self.assertIn("2022--2023", gaps)
        self.assertIn("sem esclarecer se são grupos distintos de estudantes", gaps)

        audit = (ROOT / "docs/tcc/AUDITORIA-ESTUDOS-SINTESE.md").read_text(encoding="utf-8")
        self.assertIn("semestre", audit)
        self.assertIn("2023--2024 e 2022--2023", audit)
        self.assertIn("Excluído após resumo", audit)
        self.assertIn("A triagem não encontrou resultado explícito de aprendizagem matemática no resumo", audit)
        results = (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8")
        self.assertIn("Pendente: texto integral da tese não recuperado; MMAT não aplicado.", results)
        self.assertIn("não tratados como verificados no texto integral", results)
        slides = " ".join(
            (ROOT / "presentation/slides.md").read_text(encoding="utf-8").split()
        )
        self.assertIn("Dois exemplos dos textos recuperados; ilustram limites, não sua frequência no corpus.", slides)
        results = (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8")
        self.assertIn("Pendente: texto integral da tese não recuperado; MMAT não aplicado.", results)

    def test_defense_pptx_is_exported_from_the_slidev_deck(self):
        slidev_readme = (ROOT / "presentation/README.md").read_text(encoding="utf-8")
        tcc_readme = " ".join((TCC / "presentation/README.md").read_text(encoding="utf-8").lower().split())
        slides = (ROOT / "presentation/slides.md").read_text(encoding="utf-8")
        self.assertIn("deck canônico da defesa", slidev_readme.lower())
        self.assertIn("24 slides", slidev_readme)
        self.assertIn("defesa-tcc.pptx", slidev_readme)
        self.assertIn("defesa-tcc.pptx", tcc_readme)
        self.assertIn("exportado do deck slidev", tcc_readme)
        self.assertFalse((TCC / "presentation/ensino_personalizado_de_matematica_tcc.pptx").exists())
        self.assertFalse((ROOT / "scripts/generate_tcc_presentation.py").exists())
        self.assertFalse((TCC / "presentation/APRESENTACAO_TCC_SLIDES_CONTEUDO.md").exists())
        self.assertEqual(len(re.findall(r"^layout: \w+$", slides, re.M)), 24)

    def test_speech_lives_in_presenter_notes_and_script(self):
        for path in (ROOT / "presentation/README.md", ROOT / "docs/tcc/PRESENTATION_GOVERNANCE.md"):
            document = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn("a fala integra o deck canônico como notas do apresentador", document)
            self.assertIn("roteiro_falas_tcc.md", document)
            self.assertIn("test_presentation_script.py", document)
            self.assertNotIn("validação da orientação", document)
        export_readme = " ".join(
            (TCC / "presentation/README.md").read_text(encoding="utf-8").lower().split()
        )
        self.assertIn("roteiro de falas do deck canônico slidev", export_readme)
        self.assertIn("notas do apresentador", export_readme)

    def test_public_evidence_note_states_scope_without_private_workflow(self):
        note_path = ROOT / "docs/TCC_REPRODUCIBILITY_NOTE.md"
        note = note_path.read_text(encoding="utf-8")
        normalized_note = " ".join(note.split())
        self.assertIn("a seleção original continua com 15 estudos", normalized_note.lower())
        self.assertIn("dois não têm cópia verificável (Sokkhey e Zeng)", normalized_note)
        self.assertIn("14 relatórios empíricos recuperados", normalized_note)
        self.assertIn("SUPPORTED", normalized_note)
        self.assertNotIn("adjudicação humana", normalized_note.lower())
        self.assertNotIn("Rafael Zanin", normalized_note)
        self.assertNotIn("Manassés Ribeiro", normalized_note)
        self.assertNotIn("feedback/private", normalized_note)
        self.assertNotIn("compile_tcc.py", normalized_note)
        self.assertFalse((ROOT / "docs/TCC_FEEDBACK_WORKFLOW.md").exists())

    def test_public_status_and_defense_artifacts_are_currently_distinguished(self):
        status = (ROOT / "docs/tcc/ESTADO-ATUAL-TCC.md").read_text(encoding="utf-8")
        coverage = json.loads(
            (ROOT / "research/data/study_contribution_current.json").read_text(encoding="utf-8")
        )
        self.assertIn(date.fromisoformat(coverage["review_date"]).strftime("%d/%m/%Y"), status)
        self.assertIn("Nas 14 avaliações MMAT dos estudos com texto recuperado, S1 recebeu 14 Y e S2 recebeu 13 Y e 1 CT", status)
        self.assertIn("Slidev em 24 slides", status)
        self.assertIn("defesa-tcc.pptx", status)
        self.assertNotIn("exportação paralela", status)
        self.assertNotIn("Colab CLI", status)
        self.assertNotIn("MCP", status)
        slides = (ROOT / "presentation/slides.md").read_text(encoding="utf-8")
        self.assertIn("o autor conferiu S1 (14 Y) e S2 (13 Y; 1 CT)", slides)
        self.assertIn("sem escore agregado", slides)
        self.assertNotIn("não usar na defesa", slides)
        self.assertNotIn("Snapshot: 03/09/2026", slides)
        self.assertNotIn("Snapshot adjudicado: 03/09/2026", slides)
        self.assertNotIn("Sokkhey (E10)", slides)  # E10 reassigned after Sokkhey removal
        self.assertNotIn("não receberam MMAT", slides)

    def test_presentation_governance_matches_current_article_access_counts(self):
        registry_path = ROOT / "research/data/mmat_current_study_registry.csv"
        with registry_path.open(encoding="utf-8-sig", newline="") as source:
            records = list(csv.DictReader(source))

        candidates = [
            record for record in records
            if record["empirical_status"] != "empirical_status_not_applicable"
        ]
        historical_empirical = sum(
            record["empirical_status"] == "empirical_confirmed_external"
            for record in candidates
        )
        pending_full_text = sum(
            record["empirical_status"] == "empirical_full_text_pending"
            for record in candidates
        )
        abstract_excluded = sum(
            record["empirical_status"] == "empirical_outside_mathematics_scope"
            for record in candidates
        )
        self.assertEqual(
            (len(candidates), historical_empirical, pending_full_text, abstract_excluded),
            (17, 15, 1, 1),
        )

        governance = " ".join((ROOT / "docs/tcc/PRESENTATION_GOVERNANCE.md").read_text(encoding="utf-8").split())
        self.assertIn("15 permanecem na seleção empírica original", governance)
        self.assertIn("texto recuperado para 14", governance)
        self.assertIn("Sokkhey permanece na seleção original sem apreciação MMAT", governance)
        self.assertIn("Zeng não foi recuperado e está fora dos 15", governance)
        self.assertIn("um registro foi excluído após resumo", governance)
        self.assertNotIn("cinco foram apreciados", governance)
        self.assertNotIn("nove dos 17 candidatos empíricos", governance)
        note = (ROOT / "docs/TCC_REPRODUCIBILITY_NOTE.md").read_text(encoding="utf-8")
        normalized_note = " ".join(note.split())
        self.assertIn("dois não têm cópia verificável (Sokkhey e Zeng)", normalized_note)
        self.assertIn("Um foi excluído após a triagem do resumo", normalized_note)
        self.assertNotIn("os cinco candidatos restantes foram apreciados", normalized_note)
        slides = " ".join(
            (ROOT / "presentation/slides.md").read_text(encoding="utf-8").split()
        )
        self.assertIn("Sokkhey, sem cópia verificável, foi retirado após a defesa, como Zeng, que já estava fora da seleção. Nenhum dos dois recebeu apreciação MMAT.", slides)
        self.assertIn("1 excluído após resumo", slides)
        self.assertNotIn("cinco candidatos foram apreciados por resumo/metadados", slides)
        self.assertNotIn("17 estudos empíricos provisórios", slides)
        self.assertNotIn("Submeter o MMAT a um segundo avaliador independente", slides)
        self.assertIn("Aplicar o protocolo com docentes, após parecer ético.", slides)
        self.assertIn("o autor conferiu S1 (14 Y) e S2 (13 Y; 1 CT)", slides)
        self.assertIn("Nos três estudos de métodos mistos, respostas dos componentes qualitativo e quantitativo seguem identificadas como assistidas por IA", slides)
        self.assertNotIn("3 de 98", slides)
        self.assertIn("Sokkhey, sem cópia verificável, foi retirado após a defesa", slides)
        self.assertNotIn("validação humana pendente", slides)

        ai_appendix = (ROOT / "results/tcc/postextuais/ferramentas-ia.tex").read_text(encoding="utf-8")
        self.assertNotIn("exploração abaixo do corte", ai_appendix)
        self.assertIn("A extração dos dados não foi conferida pelo autor", ai_appendix)
        self.assertNotIn("respostas históricas de Sokkhey", ai_appendix)
        self.assertNotIn("OpenCode", ai_appendix)
        self.assertNotIn("98 respostas", ai_appendix)
        self.assertNotIn("95 respostas", ai_appendix)
        self.assertIn("O autor leu os 14 estudos incluídos, com leitura parcial de uma tese e de um artigo, e conferiu as respostas MMAT e as evidências localizadas", ai_appendix)
        self.assertNotIn(".github/prompts", ai_appendix)

    def test_study_specific_quantitative_claims_have_primary_source_locators(self):
        results = (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8")
        self.assertIn(r"\cite[seção~6]{UniversityMathematics2026_6919}", results)
        self.assertIn("não demonstra equivalência", results)
        self.assertIn(r"\cite[Tabela~3]{Enhancing2025_012}", results)
        self.assertIn("Tabela~3 (página física 15)", results)
        self.assertNotIn("p.~105", results)
        self.assertIn("pré-teste", results)
        self.assertIn("não isolam o efeito", results)

    def test_recovered_article_authors_and_limit_locator_match_primary_texts(self):
        bibliography = (TCC / "referencias.bib").read_text(encoding="utf-8")
        self.assertIn(
            r"author = {Aleksandar Peji{\'c} and {Stani{\'c} Molcer}, Piroska",
            bibliography,
        )
        audit = (ROOT / "docs/tcc/AUDITORIA-ESTUDOS-SINTESE.md").read_text(encoding="utf-8")
        self.assertIn("PDF p. 5; artigo p. 654", audit)
        self.assertIn("classifica estudantes em categorias operacionais de desempenho", audit)
        self.assertNotIn("classifica estudantes em níveis de proficiência matemática", audit)
        self.assertIn("não são uma medida validada de proficiência individual", audit)
        self.assertIn("diferença relativa entre os ganhos médios dos grupos", audit)
        self.assertIn("primeiro ano de Engenharia Industrial, com dados de 2017 a 2021", audit)

    def test_recovered_studies_are_cited_with_precise_units_and_boundaries(self):
        # Study details are reported in chapter 4, not anticipated in chapter 2.
        foundation = (TCC / "conteudo/fundamentacao.tex").read_text(encoding="utf-8")
        results = (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8")
        for detail in ("classifica estudantes em três categorias operacionais de desempenho",
                       "50 estudantes do primeiro ano de Engenharia Industrial, observados entre 2017 e 2021"):
            self.assertIn(detail, results)
            self.assertNotIn(detail, foundation)
        limitations = results.split(r"\section{Limitações e Contribuições da Revisão}", 1)[1]
        self.assertIn("as três categorias operacionais não têm equivalência demonstrada com os níveis oficiais do PISA", limitations)
        self.assertIn(r"\citeonline{Math2021_001}", results)
        self.assertIn(r"\citeonline{Machine2024_009}", results)
        self.assertIn(r"\citeonline{Design2025_004}", results)
        self.assertIn("taxa de melhoria do efeito de aprendizagem", results.lower())
        self.assertIn("a taxa é definida pelos autores", results.lower())
        self.assertIn("4.568 passos nos quais os estudantes executaram as próprias ações.", results)
        self.assertIn("A nota 5 esclarece que o subconjunto inclui", results)

        conclusion = (TCC / "conteudo/conclusao.tex").read_text(encoding="utf-8")
        for purpose in ("predição/classificação (sete estudos)", "personalização ou STI (três)",
                        "intervenção didática (dois)", "modelagem cognitiva (um)", "integração curricular (um)"):
            self.assertIn(purpose, conclusion)

    def test_prototype_specification_uses_fewer_cohesive_sections(self):
        specification = (TCC / "conteudo/prototipo.tex").read_text(encoding="utf-8")
        headings = re.findall(r"^\\section\{([^}]+)\}", specification, re.M)
        self.assertEqual(
            headings,
            [
                "Princípios e Requisitos",
                "Protocolo de Avaliação da Especificação Conceitual",
                "Arquitetura de Referência",
            ],
        )
        self.assertNotIn(r"\begin{itemize}", specification)
        self.assertNotIn(r"\begin{enumerate}", specification)
        self.assertIn("No plano funcional", specification)
        self.assertIn("No plano não funcional", specification)

    def test_discussion_bounds_gap_claims_and_avoids_prose_bold(self):
        discussion = (TCC / "conteudo/resultados.tex").read_text(encoding="utf-8")
        review = (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8")
        limitations = review.split(r"\section{Limitações e Contribuições da Revisão}", 1)[1]
        self.assertNotIn("lacunas mais recorrentes", discussion.lower())
        self.assertIn("A inclusão no corpus não comprova leitura integral dos textos, figuras e apêndices", limitations)
        self.assertNotIn("adjudicação", discussion)
        # Counts stay in chapter 4; the discussion must not restate them.
        self.assertNotIn(r"\ref{tab:mmat-contagens}", discussion)
        self.assertIn("foram apreciados separadamente, sem contar estudos adicionais", review)
        self.assertNotIn("parte deles se baseou em resumos e metadados", discussion)
        self.assertNotIn(r"\textbf{OE", discussion)
        self.assertIn(r"\ref{sec:limitacoes-revisao}", discussion)
        gaps = review.split(r"\section{Tendências e Lacunas}", 1)[1].split(
            r"\section{Limitações e Contribuições da Revisão}", 1
        )[0]
        self.assertIn("sem estimativa de frequência ou atribuição de ausência a toda a literatura", gaps)

    def test_abstract_reports_operational_selection_and_limits_gap_claims(self):
        abstract = (TCC / "pretextuais/resumo.tex").read_text(encoding="utf-8")
        self.assertIn("A seleção reúne 14 estudos, todos com texto completo recuperado e apreciação MMAT", abstract)
        self.assertIn("26 grupos de requisitos", abstract)
        for removed in ("priorização operacional", "mantidos provisoriamente", "adjudicação", "único pesquisador", "DOI/URL"):
            self.assertNotIn(removed, abstract)
        self.assertIn("A apreciação é apresentada por critério, sem escore agregado", abstract)
        self.assertIn("diferenças entre desempenho, previsão, proficiência, competência e aprendizagem", abstract)
        self.assertIn("base documental de apoio à interpretação docente", abstract)
        prototype = (TCC / "conteudo/prototipo.tex").read_text(encoding="utf-8")
        self.assertIn("apoiar a decisão pedagógica sem substituir o professor", prototype)
        self.assertNotIn("2.486 para a elegibilidade", abstract)
        self.assertNotIn("lacunas relacionadas à explicabilidade", abstract)
        # Process details live in the body, not in the abstract.
        for detail in ("S1/S2", "Q1--Q5", "estudo 8", "busca histórica"):
            self.assertNotIn(detail, abstract)
        results = (TCC / "conteudo/resultados.tex").read_text(encoding="utf-8")
        method = (TCC / "conteudo/metodologia.tex").read_text(encoding="utf-8")
        conclusion = (TCC / "conteudo/conclusao.tex").read_text(encoding="utf-8")
        review = (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8")
        # MMAT counts are reported once, in chapter 4; chapter 6 discusses them without repeating.
        self.assertIn(r"A Tabela~\ref{tab:mmat-contagens} conta respostas por critério", review)
        self.assertNotIn(r"As contagens MMAT da Tabela~\ref{tab:mmat-contagens}", results)
        self.assertIn(r"Os relatórios de \citeonline{Multimodels2020_002} e de \citeonline{Zeng2025_6923} não foram apreciados por falta do texto integral", review)
        self.assertIn(r"Os relatórios de \citeonline{Zeng2025_6923} e de \citeonline{Multimodels2020_002} não foram recuperados", conclusion)
        self.assertIn("sem estimativa de frequência", review)
        self.assertIn("não foram avaliados quanto à elegibilidade e podem conter estudos elegíveis", review)
        self.assertIn(r"\ref{sec:limitacoes-revisao}", method)
        self.assertIn("A coleta não é reprodutível", conclusion)
        self.assertIn("A análise é reprodutível", conclusion)
        self.assertIn("leitura dos textos completos não são reproduzíveis", conclusion)
        self.assertIn("um único revisor, o autor", conclusion)
        self.assertNotIn("dupla avaliação independente", conclusion)
        self.assertIn("conferidas pelo autor contra as evidências localizadas, exceto as dos componentes dos três estudos de métodos mistos", conclusion)
        self.assertIn("Quatro etapas feitas com IA generativa não foram conferidas pelo autor: a extração de dados", conclusion)
        self.assertNotIn("ainda precisam de conferência humana", conclusion)
        slides = (ROOT / "presentation/slides.md").read_text(encoding="utf-8")
        self.assertNotIn("dupla avaliação independente", slides)
        self.assertIn("MMAT conferido", slides)
        self.assertNotIn("Sokkhey (E10)", slides)  # E10 reassigned after Sokkhey removal
        self.assertNotIn("um único pesquisador", slides)
        self.assertNotIn("conferência humana pendente", slides)

    def test_technical_term_is_defined_without_unclear_translation(self):
        theory = (TCC / "conteudo/fundamentacao.tex").read_text(encoding="utf-8")
        self.assertNotIn("andaimento", theory)
        self.assertIn("apoio pedagógico temporário", theory)
        self.assertIn("WoodBrunerRoss1976", theory)

    def test_research_question_follows_colon_in_same_paragraph(self):
        intro = (TCC / "conteudo/introducao.tex").read_text(encoding="utf-8")
        self.assertRegex(intro, r"problema de pesquisa: como [^\n]+\?")

    def test_architecture_uses_prose_without_bold_stage_labels(self):
        prototype = (TCC / "conteudo/prototipo.tex").read_text(encoding="utf-8")
        for term in ("Ingestão", "preparação", "modelagem", "avaliação e explicabilidade", "apresentação"):
            self.assertNotIn(r"\textbf{" + term + "}", prototype)

    def test_legacy_longtable_caption_type_has_explicit_compatibility(self):
        config = (TCC / "config_inicial.tex").read_text(encoding="utf-8")
        self.assertIn(r"\usepackage{ltcaption}", config)

    def test_search_layers_and_picos_are_quadros_not_lists(self):
        method = (TCC / "conteudo/metodologia.tex").read_text(encoding="utf-8")
        search = method.split(r"\section{Estratégia de Busca}", 1)[1].split(
            r"\section{Processo de Seleção}", 1
        )[0]
        self.assertIn(r"\label{qua:camadas-busca}", search)
        self.assertIn(r"\label{qua:picos}", search)
        self.assertNotIn(r"\begin{itemize}", search)
        self.assertNotIn(r"\begin{enumerate}", search)
        self.assertIn("CochraneChapter3", search)

    def test_technical_section_connects_targets_and_explains_terms(self):
        theory = (TCC / "conteudo/fundamentacao.tex").read_text(encoding="utf-8")
        technical = theory.split(r"\section{Técnicas Computacionais na Educação}", 1)[1].split(
            r"\section{Avaliação Automatizada e Métricas}", 1
        )[0]
        self.assertEqual(re.findall(r"\\subsection\{([^}]+)\}", technical), ["Famílias de Modelos Computacionais"])
        # Related work closes chapter 2 as its own section (co-advisor review, 2026-11-26).
        sections = re.findall(r"\\section\{([^}]+)\}", theory)
        self.assertEqual(sections[-1], "Trabalhos Relacionados")
        self.assertIn(r"\section{Trabalhos Relacionados}" + "\n" + r"\label{sec:trabalhos-relacionados}", theory)
        for phrase in ("alvo e da unidade de análise", "classe majoritária",
                       "proporção de classificações corretas", "não são sinônimos",
                       "James2021"):
            self.assertIn(phrase, technical)

    def test_coverage_caption_names_post_deduplication_universe(self):
        review = (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8")
        self.assertIn("Registros após a remoção de duplicatas, por fonte científica", review)
        self.assertNotIn("recorte versionado", review)
        self.assertNotIn("Registros identificados por fonte científica", review)
        self.assertIn(r"\section{Limitações e Contribuições da Revisão}", review)
        self.assertNotIn(r"\section{Contribuições para a Especificação do Protótipo}", review)

    def test_public_status_distinguishes_prioritization_from_eligibility(self):
        status = (ROOT / "docs/tcc/ESTADO-ATUAL-TCC.md").read_text(encoding="utf-8")
        normalized = " ".join(status.split())
        self.assertIn("2.482 avançaram à priorização histórica", normalized)
        self.assertIn("2.464 não avançaram sob a regra histórica", normalized)
        self.assertNotIn("2.486 submetidos à elegibilidade", normalized)

    def test_bncc_short_call_preserves_institutional_responsibility(self):
        bib = (TCC / "referencias.bib").read_text(encoding="utf-8")
        bncc = bib.split("@misc{BNCC2018,", 1)[1].split("\n}", 1)[0]
        self.assertIn("author = {{BRASIL}}", bncc)
        self.assertIn("organization = {Ministério da Educação}", bncc)

    def test_captions_follow_the_2026_institutional_template(self):
        config = (TCC / "config_inicial.tex").read_text(encoding="utf-8")
        self.assertIn(r"\captionstyle[\raggedright]{\raggedright}", config)
        self.assertIn(r"{\SingleSpacing\ABNTEXfontereduzida\raggedright\textbf{Fonte:}", config)
        self.assertNotIn(r"\captionstyle{\centering}", config)

    def test_mmat_preserves_readable_type_in_a_portrait_width_table(self):
        generator = (ROOT / "research/src/analysis/mmat_current_tcc_table.py").read_text(encoding="utf-8")
        review = (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8")
        table = (ROOT / "research/exports/references/mmat_current_tcc_table.tex").read_text(encoding="utf-8")
        mmat = review.split(r"\section{Avaliação Metodológica com o MMAT}", 1)[1]
        config = (TCC / "config_inicial.tex").read_text(encoding="utf-8")
        self.assertIn(r"\TCCQuadroSetup{qua:mmat-reavaliacao-atual}", table)
        self.assertIn(r"\setlength{\tabcolsep}{2pt}", generator)
        self.assertIn("def _caption_width_measurement(", generator)
        self.assertIn(r"\settowidth{\LTcapwidth}{\begin{tabular}{", generator)
        self.assertIn(r"\setlength{\LTleft}{\fill}", generator)
        self.assertIn(r"\setlength{\LTright}{\fill}", generator)
        self.assertIn(r"\multicolumn{9}{r}{\textit{Continua na próxima página}}", generator)
        for width in ("4.5",):
            self.assertIn("p{" + width + "cm}", generator)
        self.assertNotIn(r"\resizebox", generator)
        self.assertNotIn(r"\Needspace{18\baselineskip}", review)
        self.assertNotIn(r"\Needspace{18\baselineskip}", generator)
        self.assertIn(r"\textbf{S1}", table)
        self.assertIn(r"\textbf{S2}", table)
        self.assertNotIn(r"\textbf{Estado}", table)
        self.assertLess(
            table.index(r"\TCCQuadroFonte{Elaborado pelo autor (2026).}"),
            table.index(r"\TCCQuadroNota{"),
        )
        self.assertEqual(table.count(r"\TCCQuadroFonte{Elaborado pelo autor (2026).}"), 2)
        self.assertEqual(table.count(r"\TCCQuadroNota{"), 2)
        self.assertNotIn(r"\textit{Nota:}", table)
        self.assertNotIn("Um registro foi excluído após a triagem", table)
        self.assertNotIn("um único revisor", review)
        self.assertNotIn("dupla avaliação independente", review)
        self.assertIn("não foram convertidos em escore agregado ou síntese final de qualidade", review)
        self.assertIn("14 estudos do corpus", table)
        note = table.split(r"\TCCQuadroNota{", 1)[1].splitlines()[0]
        self.assertLessEqual(len(note), 450)
        self.assertIn(r"A categoria 4 foi adaptada à modelagem computacional da tese de \citeonline{Computational2017_008}", review)
        self.assertIn(r"\TCCQuadroSetup{qua:mmat-reavaliacao-atual}", table)
        self.assertIn(r"\SingleSpacing\fontsize{10}{12}\selectfont", config)

    def test_he_mmat_interpretation_matches_the_provisional_ledger_design(self):
        with (ROOT / "research/data/mmat_reassessment_current.csv").open(
            encoding="utf-8-sig", newline=""
        ) as handle:
            he = next(row for row in csv.DictReader(handle) if row["study_id"] == "6915")
        self.assertEqual(he["design"], "quantitative_nonrandomized")

        review = (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8")
        mmat = review.split(r"\section{Avaliação Metodológica com o MMAT}", 1)[1].split(
            r"\section{Tendências e Lacunas}", 1
        )[0]
        limitations = review.split(r"\section{Limitações e Contribuições da Revisão}", 1)[1]
        self.assertIn("componente escolar", mmat)
        self.assertIn("quantitativo não randomizado", mmat)
        self.assertIn("controle de confundidores", mmat)
        self.assertIn("administração da intervenção", mmat)
        self.assertNotIn("adjudicação", mmat)
        self.assertIn(r"\citeonline[seção 4.1, Tabela~2]{Innovative2023_005}", mmat)
        self.assertIn(r"p=0{,}583", limitations)
        self.assertIn("18 casos sem desfecho válido", limitations)
        self.assertIn("procedimento de alocação", limitations)
        self.assertIn(r"\citeonline{Computational2017_008}", mmat)
        self.assertIn("79 estudantes", review)
        self.assertIn("10.052 passos", review)
        self.assertIn("unidade de avaliação", mmat)
        self.assertNotIn("S1, S2 e Q1--Q5 ficaram sem resposta", mmat)
        self.assertIn("categoria 4 adaptada", mmat)
        self.assertIn("S1, S2 e Q1 receberam Y", mmat)
        self.assertIn("Q2--Q5 permaneceram CT", mmat)
        self.assertIn("não demonstra eficácia do protótipo", review)
        self.assertNotIn("quantitativo descritivo", mmat)
        self.assertNotIn("próprios de outra categoria", mmat)

    def test_defense_demonstrates_traceability_and_distinguishes_proposal_from_application(self):
        slides = (ROOT / "presentation/slides.md").read_text(encoding="utf-8")
        for phrase in ("R02", "R20", "26 grupos", "rastreabilidade", "consistência da arquitetura",
                       "correspondência conceitual", "condições de viabilidade",
                       "11.875 registros após a remoção histórica de 29 duplicatas",
                       "Page et al. (2021)", "Hong et al. (2018)", "National Research Council (2001)"):
            self.assertIn(phrase, slides)
        self.assertNotIn("um futuro protocolo de avaliação", slides)

    def test_reader_facing_technical_terms_have_context_not_only_acronyms(self):
        method = (TCC / "conteudo/metodologia.tex").read_text(encoding="utf-8")
        appendix = (TCC / "postextuais/apendice.tex").read_text(encoding="utf-8")
        theory = (TCC / "conteudo/fundamentacao.tex").read_text(encoding="utf-8")
        review = (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8")
        self.assertIn("O processo reuniu identificação, deduplicação, triagem, priorização por relevância e verificação de elegibilidade", method)
        self.assertIn("funciona como índice da origem dos dados analisados", appendix)
        self.assertIn("resumos criptográficos", appendix)
        self.assertIn("diferença entre reproduzir o conjunto analisado e iniciar uma nova coleta", appendix)
        for phrase in ("média harmônica", "falsos positivos", "concordância", "calibração"):
            self.assertIn(phrase, theory)
        for phrase in ("regras de classificação", "redes neurais multicamadas",
                        "campos aleatórios condicionais", "comparação entre modelos",
                       "aprendizagem cooperativa"):
            self.assertIn(phrase, (theory + review).lower())

    def test_active_acronym_list_is_alphabetical_and_covers_terms_used_in_text(self):
        main = (TCC / "main.tex").read_text(encoding="utf-8")
        glossary = re.search(r"\\begin\{siglas\}(.*?)\\end\{siglas\}", main, re.S)
        self.assertIsNotNone(glossary)
        entries = re.findall(r"\\item\[([^\]]+)\]", glossary.group(1))
        self.assertEqual(entries, sorted(entries, key=str.casefold))

        for acronym in (
            "AIC", "BIC", "CORE", "CRF", "CSV", "CT", "ECE", "EEG", "F1", "HTML", "JSON", "MLP",
            "OE", "PCA", "PDF", "PICOS", "RN", "ROC", "ROC-AUC", "SHA-256",
            "TIMSS", "URL", "RIPPER",
        ):
            self.assertIn(fr"\item[{acronym}]", glossary.group(1))
        self.assertIn(r"\item[LGPD]", glossary.group(1))
        self.assertNotIn(r"\item[ANN]", glossary.group(1))
        self.assertNotIn(r"\item[XAI]", glossary.group(1))
        for unused in ("ABNT", "LR"):
            self.assertNotIn(fr"\item[{unused}]", glossary.group(1))
        acronym_file = (TCC / "pretextuais/acronimos.tex").read_text(encoding="utf-8")
        self.assertIn(r"\newacronym{ece}{ECE}", acronym_file)
        self.assertIn(r"\newacronym{oe}{OE}", acronym_file)

    def test_disambiguating_year_suffixes_are_used_in_reference_entries(self):
        style = (TCC / "abnetx2/abntex2-alf.bst").read_text(encoding="utf-8")
        formatter = style.split("FUNCTION {format.year}", 1)[1].split(
            "FUNCTION {format.year.presented}", 1
        )[0]
        self.assertIn("year.label n.dashify", formatter)
        date_formatter = style.split("FUNCTION {format.date}", 1)[1].split(
            "FUNCTION {format.btitle}", 1
        )[0]
        self.assertIn("year.label n.dashify", date_formatter)
        self.assertIn("@misc{BNCC2018,", (TCC / "referencias.bib").read_text(encoding="utf-8"))
        self.assertIn("@misc{LGPD2018,", (TCC / "referencias.bib").read_text(encoding="utf-8"))
        self.assertIn("@article{MMAT2018,", (TCC / "referencias.bib").read_text(encoding="utf-8"))
        self.assertIn("@misc{MMATGuide2018,", (TCC / "referencias.bib").read_text(encoding="utf-8"))

    def test_abstract_keeps_essential_results_within_the_ifc_word_range(self):
        abstract = (TCC / "pretextuais/resumo.tex").read_text(encoding="utf-8")
        portuguese = abstract.split(r"\begin{resumo}", 1)[1].split(r"\vspace", 1)[0]
        english = abstract.split(r"\begin{resumo}[Abstract]", 1)[1].split(r"\vspace", 1)[0]
        self.assertIn("fluxo automatizado e versionado", portuguese)
        self.assertNotIn("pipeline", portuguese.lower())
        self.assertIn("versioned processing workflow", english)
        self.assertNotIn("pipeline", english.lower())
        speaker_script = (TCC / "presentation/ROTEIRO_FALAS_TCC.md").read_text(encoding="utf-8")
        self.assertNotIn("pipeline", speaker_script.lower())
        slide_source = (ROOT / "presentation/slides.md").read_text(encoding="utf-8")
        self.assertNotIn("pipeline", slide_source.lower())
        bodies = []
        for text in (portuguese, english):
            body = text.split(r"\noindent", 1)[1].strip()
            self.assertEqual(len(re.split(r"\n\s*\n", body)), 1)
            words = body.replace(r"\textit", "").replace("{", "").replace("}", "").split()
            self.assertGreaterEqual(len(words), 150)
            self.assertLessEqual(len(words), 500)
            for credit in ("2025", "Catarinense", "financiamento", "funding",
                           "11.904", "11,904", "17 relatórios", "17 reports"):
                self.assertNotIn(credit, body)
            bodies.append(body)
        self.assertIn("14 estudos", bodies[0])
        self.assertIn("26 grupos de requisitos", bodies[0])
        self.assertIn("14 studies", bodies[1])
        self.assertIn("26 requirement groups", bodies[1])
        self.assertIn("não demonstra eficácia educacional", bodies[0])
        self.assertIn("does not demonstrate the educational effectiveness", bodies[1])

    def test_prisma_appendix_keeps_abstract_gaps_and_links_public_materials(self):
        appendix = (TCC / "postextuais/apendice.tex").read_text(encoding="utf-8")
        normalized = " ".join(appendix.split())
        self.assertIn("2 & Resumo & Parcial:", normalized)
        self.assertIn("critérios gerais", normalized)
        self.assertIn("datas individuais da última consulta em cada fonte", normalized)
        self.assertIn("número de participantes não é agregado", normalized)
        self.assertIn("financiamento", normalized)
        self.assertIn("pré-registro", normalized)
        self.assertRegex(
            normalized,
            r"https://github\.com/thalesfb/ccw/tree/[0-9a-f]{40}/research",
        )
        self.assertIn(
            "identificam explicitamente o trabalho como revisão sistemática de técnicas computacionais",
            normalized,
        )
        registration = next(line for line in appendix.splitlines() if line.startswith("24a &"))
        protocol = next(line for line in appendix.splitlines() if line.startswith("24b &"))
        amendments = next(line for line in appendix.splitlines() if line.startswith("24c &"))
        self.assertIn("não houve registro em plataforma de pré-registro", registration)
        self.assertIn("não disponibiliza um protocolo autônomo e consolidado", protocol)
        self.assertNotIn("histórico público do repositório", protocol)
        self.assertNotIn("Projeto de Trabalho de Conclusão de Curso", protocol)
        self.assertIn("Em relação ao planejamento inicial", amendments)
        self.assertIn("esclarece que o corte 4,0 foi uma escolha prática do autor, sem calibração", amendments)
        risk_of_bias = next(line for line in appendix.splitlines() if line.startswith("18 &"))
        self.assertIn("Risco de viés — resultados", risk_of_bias)
        self.assertIn("Não apresentado", risk_of_bias)
        self.assertIn("não há resultados de avaliação formal do risco de viés para cada estudo incluído", risk_of_bias)
        self.assertNotIn("A apreciação MMAT corresponde aos itens 11 e 18", normalized)

    def test_missing_abstract_and_cutoff_scope_limits_are_reported(self):
        results = (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8")
        conclusion = (TCC / "conteudo/conclusao.tex").read_text(encoding="utf-8")
        method = (TCC / "conteudo/metodologia.tex").read_text(encoding="utf-8")
        # Committee review (2026-12): the 4,094 missing-abstract exclusions came from an
        # enrichment placeholder, not from the protocol; percentages use 4,094.
        self.assertIn("falha de implementação", method)
        self.assertIn("4.093 campos vazios", method)
        self.assertIn("Esse subconjunto de 4.094 registros corresponde a", results)
        self.assertIn("34,48\\%", results)
        self.assertIn("43,59\\%", results)
        self.assertIn("3.198 vieram do Crossref", results)
        for text in (results, conclusion):
            self.assertIn("sensibilidade", text)
        for text in (method, results, conclusion):
            self.assertIn("117", text)
            self.assertIn("tinham até 10 palavras", text)
            self.assertIn("pouca informação para a triagem automatizada", text)
            self.assertIn("regra operacional do autor, sem calibração", text)
            self.assertNotIn("sem fundamento metodológico", text)
        self.assertIn("dentro do prazo e dos recursos do trabalho", method)
        self.assertIn("4.094 registros sem resumo", conclusion)
        for detail in ("34,48", "43,59", "4.314"):
            self.assertNotIn(detail, conclusion)
        self.assertIn("Os registros abaixo do corte não foram avaliados quanto à elegibilidade", results)
        self.assertIn("podem conter estudos elegíveis", results)
        self.assertIn("os resultados representam os registros de maior escore, não todo o conjunto elegível", results)
        self.assertNotIn("exploração abaixo do corte", method)
        self.assertNotIn("exploração abaixo do corte", conclusion)
        ai_appendix = (TCC / "postextuais/ferramentas-ia.tex").read_text(encoding="utf-8")
        self.assertNotIn("exploração abaixo do corte", ai_appendix)
        self.assertNotIn("129 registros", method)
        summary = (TCC / "pretextuais/resumo.tex").read_text(encoding="utf-8")
        self.assertIn("o autor escolheu na prática o corte de relevância 4,0, sem calibração", summary)
        self.assertIn("the author chose the 4.0 relevance cutoff in practice, without calibration", summary)
        for count in ("13 de 45", "29 de 54", "5 de 30", "13 of 45", "29 of 54", "5 of 30", "47 registros", "13 a 356", "45, 157 e 473"):
            self.assertNotIn(count, results)
            self.assertNotIn(count, summary)

    def test_new_abbreviations_are_expanded_before_first_use(self):
        abstract = (TCC / "pretextuais/resumo.tex").read_text(encoding="utf-8")
        methodology = (TCC / "conteudo/metodologia.tex").read_text(encoding="utf-8")
        appendix = (TCC / "postextuais/apendice.tex").read_text(encoding="utf-8")
        for text in (abstract,):
            self.assertIn(r"Preferred Reporting Items for Systematic Reviews and Meta-Analyses} (PRISMA)", text)
            self.assertIn(r"Mixed Methods Appraisal Tool} (MMAT)", text)
        self.assertIn(r"Secure Hash Algorithm} de 256 bits (SHA-256)", appendix)
        theory = (TCC / "conteudo/fundamentacao.tex").read_text(encoding="utf-8")
        self.assertIn(r"Repeated Incremental Pruning to Produce Error Reduction} (RIPPER)", theory)
        self.assertIn(r"Digital Object Identifier} (DOI", methodology)
        self.assertIn(r"Uniform Resource Locator} (URL", methodology)
        self.assertIn(r"Comma-Separated Values} (CSV", methodology)
        self.assertIn(r"JavaScript Object Notation} (JSON", appendix)
        self.assertIn(r"HyperText Markup Language} (HTML", methodology)
        self.assertIn(r"Can't tell} (CT", (TCC / "conteudo/metodologia.tex").read_text(encoding="utf-8"))
        self.assertIn(r"COnnecting REpositories} (CORE)", abstract)
        main = (TCC / "main.tex").read_text(encoding="utf-8")
        pdf_definition = r"\item[PDF] \textit{Portable Document Format}"
        self.assertIn(pdf_definition, main)
        self.assertLess(main.index(pdf_definition), main.index(r"\include{conteudo/introducao}"))
        self.assertIn("a ausência de avaliação é distinta de ct e não constitui resposta adicional do instrumento", methodology.lower())
        intro = (TCC / "conteudo/introducao.tex").read_text(encoding="utf-8")
        protocol = (TCC / "conteudo/protocolo-docente.tex").read_text(encoding="utf-8")
        self.assertIn("Programa Internacional de Avaliação de Estudantes (PISA, na sigla em inglês)", intro)
        objectives = intro.split(r"\section{Objetivos}", 1)[1].split(
            r"\section{Estrutura do Trabalho}", 1
        )[0]
        self.assertIn("objetivos específicos", objectives)
        for key in ("OE1", "OE2", "OE3", "OE4"):
            self.assertIn(f"\\item ({key})", objectives)
        self.assertIn("Instituto Federal Catarinense (IFC)", protocol)
        self.assertIn("Lei Geral de Proteção de Dados Pessoais (LGPD)", theory)
        self.assertIn("carbeto de silício (SiC)", (TCC / "conteudo/resultadosesperados.tex").read_text(encoding="utf-8"))


    def test_partial_requirement_links_are_explicit_in_acceptance_table(self):
        acceptance = (TCC / "conteudo/aceitacao-cenarios.tex").read_text(encoding="utf-8")
        self.assertIn("R04 tem vínculo parcial em F04 e F07", acceptance)
        self.assertIn("F04 & R04 parcial, R09, R15", acceptance)
        self.assertIn("F05 & R03, R23 parcial, R24 parcial, R26", acceptance)
        self.assertIn("F07 & R04 parcial, R06, R10, R11", acceptance)
        self.assertIn("R24 tem vínculo parcial em F05", acceptance)
        self.assertIn("R17 circunscreve os testes sintéticos", acceptance)
        self.assertIn("R12 permanece como requisito a operacionalizar", acceptance)
        self.assertIn(r"\caption{Vínculos entre funções, requisitos e critérios de aceitação.}", acceptance)


if __name__ == "__main__":
    unittest.main()
