"""Módulo para criação de visualizações da revisão sistemática."""

from __future__ import annotations

import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import matplotlib

# Exports and CI run headlessly; selecting Agg avoids a dependency on Tcl/Tk
# and makes the generated figures reproducible across developer machines.
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from matplotlib.patches import Rectangle

from ..config import load_config

logger = logging.getLogger(__name__)

# Configuração do estilo
plt.style.use('default')
sns.set_palette("husl")


class ReviewVisualizer:
    """Gera visualizações para revisão sistemática."""

    def __init__(self, output_dir: Optional[Path] = None):
        """Initialize visualizer.

        Args:
            output_dir: Diretório para salvar gráficos
        """
        self.config = load_config()
        config = self.config

        if output_dir is None:
            output_dir = Path(config.database.exports_dir) / "visualizations"

        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # Configurar estilo
        self._setup_style()

    def _setup_style(self):
        """Configure matplotlib style for academic papers."""
        plt.rcParams.update({
            'figure.figsize': (10, 6),
            'font.size': 11,
            'axes.titlesize': 12,
            'axes.labelsize': 11,
            'xtick.labelsize': 10,
            'ytick.labelsize': 10,
            'legend.fontsize': 10,
            'figure.titlesize': 14,
            'font.family': 'serif',
            'axes.grid': True,
            'grid.alpha': 0.3,
            'axes.spines.top': False,
            'axes.spines.right': False,
        })

    def prisma_flow_diagram(
        self,
        stats: Dict[str, int],
        save_path: Optional[Path] = None,
    ) -> Path:
        """Create PRISMA flow diagram.

        Args:
            stats: Dictionary with PRISMA statistics
            save_path: Path to save the diagram

        Returns:
            Path to saved diagram
        """
        if save_path is None:
            save_path = self.output_dir / "prisma_flow.png"

        if "reports_sought" in stats:
            # At 16 cm in the manuscript, 22 pt on this 16-inch canvas is 8.66 pt.
            fig, ax = plt.subplots(figsize=(16, 10.5))
            ax.set_xlim(0, 16)
            ax.set_ylim(0, 10.5)
            ax.axis("off")
            fig.patch.set_facecolor("white")
            def count(key: str) -> str:
                return f"{int(stats[key]):,}".replace(",", ".")
            def display_count(value: int) -> str:
                return f"{int(value):,}".replace(",", ".")
            retrieval = stats.get("current_source_retrieval") or {}
            if retrieval:
                sought = int(retrieval["reports_sought"])
                not_retrieved = int(retrieval["reports_not_retrieved"])
                assessed = int(retrieval["reports_assessed_at_full_text"])
                full_text_exclusions = int(retrieval["full_text_exclusions"])
                recovered = int(retrieval["recovered_empirical_reports"])
                historical_included = int(retrieval["historical_empirical_selection"])
                historical_unretrieved = int(
                    retrieval["historical_empirical_without_verifiable_copy"]
                )
                if not_retrieved + assessed != sought:
                    raise ValueError("Current PRISMA retrieval counts do not reconcile")
                if full_text_exclusions + recovered != assessed:
                    raise ValueError("Current PRISMA assessment counts do not reconcile")
                if recovered + historical_unretrieved != historical_included:
                    raise ValueError("Historical inclusion and retrieval counts do not reconcile")
            else:
                sought = int(stats["reports_sought"])
                not_retrieved = int(stats["reports_not_retrieved"])
                assessed = int(stats["eligibility"])
                full_text_exclusions = int(stats["eligibility_excluded"])
                recovered = int(stats["included"])
                historical_included = recovered
                historical_unretrieved = 0
            identification = f"Registros identificados (n = {count('identification')})"
            ax.add_patch(Rectangle((0.35, 8.7), 15.3, 1.55, facecolor="#E8F4FD",
                                   edgecolor="#334155", linewidth=1.2))
            ax.text(8, 9.475, identification, ha="center", va="center",
                    fontsize=22, linespacing=1.05, color="#1f2937")
            main_x, exclusion_x = 4.0, 12.0
            box_width, box_height = 7.1, 1.12
            main_y = [7.85, 6.55, 5.25, 3.95, 2.65, 1.35]
            dedup_audit = stats.get('deduplication_audit', {}) or {}
            deterministic_rows = dedup_audit.get('deterministic_identity_duplicate_rows')
            same_report_rows = dedup_audit.get('adjudicated_same_report_duplicate_rows')
            if deterministic_rows is not None and same_report_rows is not None:
                deterministic_rows = int(deterministic_rows)
                same_report_rows = int(same_report_rows)
                if deterministic_rows + same_report_rows != int(stats['duplicates_removed']):
                    raise ValueError(
                        "PRISMA duplicate total disagrees with the deterministic and "
                        "same-report ledgers"
                    )
                duplicate_label = (
                    f"{count('duplicates_removed')} duplicatas removidas\n"
                    f"{deterministic_rows} DOI/URL; {same_report_rows} relatórios iguais (manual)\n"
                    f"Registros triados (n = {count('screening')})"
                )
            else:
                duplicate_label = (
                    f"Após remoção de {count('duplicates_removed')} duplicatas DOI/URL,\n"
                    f"registros submetidos à triagem (n = {count('screening')})"
                )
            main_labels = [
                duplicate_label,
                f"Priorização por relevância\n(n = {count('prioritization')})",
                f"Lista preliminar para leitura de resumo\n(n = {count('shortlisted')})",
                f"Relatórios procurados para texto integral\n(n = {count('reports_sought')})",
                f"Relatórios avaliados em texto integral\n(n = {display_count(assessed)})",
                (
                    f"Relatórios empíricos recuperados\n(n = {display_count(recovered)})"
                ) if retrieval else f"Seleção original\n(n = {count('included')})",
            ]
            for y, label in zip(main_y, main_labels):
                ax.add_patch(Rectangle((main_x-box_width/2, y-box_height/2),
                    box_width, box_height, facecolor="#E8F4FD", edgecolor="#334155", linewidth=1.2))
                ax.text(main_x, y, label, ha="center", va="center", fontsize=22,
                        linespacing=1.05, color="#1f2937")
            exclusions = [
                (main_y[0], f"Excluídos na triagem inicial\n(n = {count('screening_excluded')})"),
                (main_y[1], f"Não avançaram na priorização\n(n = {count('prioritization_excluded')})"),
                (main_y[2], f"Excluído após leitura do resumo\n(n = {count('abstract_screening_excluded')})"),
                (
                    main_y[3],
                    (
                        f"Relatórios não recuperados\n(n = {not_retrieved}: Sokkhey e Zeng)"
                        if retrieval else
                        f"Texto integral não recuperado\n(n = {count('reports_not_retrieved')})"
                    ),
                ),
                (main_y[4], f"Protocolo sem resultados concluídos\n(n = {display_count(full_text_exclusions)})"),
            ]
            for y, label in exclusions:
                ax.add_patch(Rectangle((exclusion_x-box_width/2, y-box_height/2),
                    box_width, box_height, facecolor="#FFF1F2", edgecolor="#B91C1C", linewidth=1.2))
                ax.text(exclusion_x, y, label, ha="center", va="center", fontsize=22,
                        linespacing=1.05, color="#7f1d1d")
                ax.annotate("", xy=(exclusion_x-box_width/2, y), xytext=(main_x+box_width/2, y),
                            arrowprops=dict(arrowstyle="->", lw=1.3, color="#B91C1C"))
            for upper, lower in zip([8.7, *[y-box_height/2 for y in main_y]], main_y):
                ax.annotate("", xy=(main_x, lower+box_height/2), xytext=(main_x, upper),
                            arrowprops=dict(arrowstyle="->", lw=1.7, color="#334155"))
            plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
            plt.savefig(save_path, dpi=220, facecolor="white")
            plt.close()
            logger.info("PRISMA full-text flow diagram saved to %s", save_path)
            return save_path

        # Keep the generated asset in the same 16:9 canvas used by the
        # presentation.  The previous 10:7 canvas plus tight bounding-box
        # export introduced large margins when the image was placed on a
        # widescreen slide.
        fig, ax = plt.subplots(figsize=(16, 9))
        ax.set_xlim(0, 16)
        ax.set_ylim(0, 9)
        ax.axis('off')
        fig.patch.set_facecolor('white')
        ax.set_facecolor('white')

        # Colors
        box_color = '#E8F4FD'
        exclude_color = '#FFE6E6'
        text_color = '#2C3E50'

        # The same asset is printed at 16 cm width: 26 pt on this 16-inch
        # canvas becomes just over 10 pt in the manuscript. Fill the canvas
        # with the nodes instead of shrinking slide-sized labels into it.
        box_width = 7.0
        box_height = 1.3
        main_x = 4.0
        exclusion_x = 12.0

        # PRISMA stats com lógica progressiva correta
        identification = int(stats.get('identification', 0))
        duplicates_removed = int(stats.get('duplicates_removed', 0))
        screening = int(stats.get('screening', 0))  # Registros únicos para triagem

        # Stage value comes from the legacy pipeline field ``eligibility``;
        # the current scientific report describes it as operational prioritization.
        eligibility = int(stats.get('eligibility', 0))

        # Incluídos finais
        included = int(stats.get('included', 0))

        # Excluídos são calculados como diferenças no fluxo progressivo
        screening_excluded = int(stats.get('screening_excluded', max(0, screening - eligibility)))
        eligibility_excluded = int(stats.get('eligibility_excluded', max(0, eligibility - included)))
        dedup_audit = stats.get('deduplication_audit', {}) or {}
        doi_excess = (dedup_audit.get('doi', {}) or {}).get('excess_rows')
        url_excess = (dedup_audit.get('url', {}) or {}).get('excess_rows')
        audit_label = "Detalhamento DOI/URL indisponível."
        if doi_excess is not None and url_excess is not None:
            audit_label = (f"Auditoria de identidade: {int(doi_excess)} excedentes DOI + "
                           f"{int(url_excess)} excedentes URL.")
        same_report_rows = dedup_audit.get('adjudicated_same_report_duplicate_rows')
        if same_report_rows is not None:
            audit_label += f" {int(same_report_rows)} relatórios iguais confirmados manualmente."
        logger.info(
            f"PRISMA stats used -> ident={identification}, dup_removed={duplicates_removed}, "
            f"screening={screening}, eligibility={eligibility}, included={included}, "
            f"screening_excl={screening_excluded}, eligibility_excl={eligibility_excluded}"
        )

        # Project-specific operational flow; it is not the full PRISMA diagram.
        boxes = [
            (main_x, 8.0, f"Registros identificados\nnas bases de dados\n(n = {identification:,})", box_color),
            (main_x, 6.55, f"Remoções por identidade\nDOI/URL\n(n = {duplicates_removed:,})", exclude_color),
            (main_x, 5.1, f"Registros do snapshot\navaliados na triagem\n(n = {screening:,})", box_color),
            (main_x, 3.65, f"Priorização operacional\n(não equivale à elegibilidade)\n(n = {eligibility:,})", box_color),
            (main_x, 2.2, f"Registros retidos\nno corpus provisório\n(n = {included:,})", box_color),
        ]

        # Exclusion boxes com contagens corretas de cada estágio
        exclusions = [
            (exclusion_x, 5.1, f"Registros excluídos\nna triagem\n(n = {screening_excluded:,})", exclude_color),
            (exclusion_x, 3.65, f"Registros excluídos\nna priorização operacional\n(n = {eligibility_excluded:,})", exclude_color),
        ]

        # Draw main flow boxes
        for x, y, text, color in boxes:
            rect = Rectangle((x - box_width/2, y - box_height/2),
                           box_width, box_height,
                           facecolor=color, edgecolor='black', linewidth=1)
            ax.add_patch(rect)
            ax.text(x, y, text, ha='center', va='center', fontsize=26,
                    linespacing=1.05, color=text_color)

        # Draw exclusion boxes
        for x, y, text, color in exclusions:
            rect = Rectangle((x - box_width/2, y - box_height/2),
                           box_width, box_height,
                           facecolor=color, edgecolor='red', linewidth=1)
            ax.add_patch(rect)
            ax.text(x, y, text, ha='center', va='center', fontsize=26,
                    linespacing=1.05, color=text_color)

        ax.text(
            8, 0.65,
            audit_label + "\nRepetições apenas por título permanecem para revisão.",
            ha='center', va='center', fontsize=26, linespacing=1.05, color='#7f1d1d'
        )

        # Draw arrows - fluxo progressivo correto
        arrow_props = dict(arrowstyle='->', lw=2, color='black')

        # Main flow arrows (pula a caixa de duplicatas removidas que é informativa)
        ax.annotate('', xy=(main_x, boxes[1][1] + box_height/2),
                   xytext=(main_x, boxes[0][1] - box_height/2),
                   arrowprops=arrow_props)
        ax.annotate('', xy=(main_x, boxes[2][1] + box_height/2),
                   xytext=(main_x, boxes[1][1] - box_height/2),
                   arrowprops=arrow_props)
        ax.annotate('', xy=(main_x, boxes[3][1] + box_height/2),
                   xytext=(main_x, boxes[2][1] - box_height/2),
                   arrowprops=arrow_props)
        ax.annotate('', xy=(main_x, boxes[4][1] + box_height/2),
                   xytext=(main_x, boxes[3][1] - box_height/2),
                   arrowprops=arrow_props)

        # Exclusion arrows
        ax.annotate('', xy=(exclusion_x - box_width/2, 5.1), xytext=(main_x + box_width/2, 5.1),
                   arrowprops=dict(arrowstyle='->', lw=1.5, color='red'))
        ax.annotate('', xy=(exclusion_x - box_width/2, 3.65), xytext=(main_x + box_width/2, 3.65),
                   arrowprops=dict(arrowstyle='->', lw=1.5, color='red'))

        plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
        plt.savefig(save_path, dpi=220, facecolor='white')
        plt.close()

        logger.info(f"PRISMA flow diagram saved to {save_path}")
        return save_path

    def papers_by_year(
        self,
        df: pd.DataFrame,
        save_path: Optional[Path] = None
    ) -> Path:
        """Create papers by year visualization.

        Args:
            df: DataFrame with papers
            save_path: Path to save the plot

        Returns:
            Path to saved plot
        """
        if save_path is None:
            save_path = self.output_dir / "papers_by_year.png"

        # Keep the chart aligned with the configured analytical period.  Raw
        # outliers remain visible in summary statistics as out_of_range_count.
        ymin = int(self.config.review.year_min)
        ymax = int(self.config.review.year_max)
        year_values = pd.to_numeric(df['year'], errors='coerce')
        df_year = df[year_values.between(ymin, ymax, inclusive='both')].copy()

        if df_year.empty:
            logger.warning("No papers with valid years found")
            return save_path

        # Create year distribution
        year_counts = df_year['year'].value_counts().sort_index()

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

        # Bar chart. The final configured year can be a partial observation
        # when the review cutoff falls before December; make that distinction
        # visible instead of presenting a partial year as a completed one.
        cutoff_date = str(getattr(self.config.review, 'cutoff_date', '') or '')
        cutoff_year = int(cutoff_date[:4]) if cutoff_date[:4].isdigit() else None
        partial_year = cutoff_year == ymax and len(cutoff_date) == 10
        bar_colors = ['#7ea6c4'] * len(year_counts)
        bar_hatches = [''] * len(year_counts)
        if partial_year:
            bar_colors[-1] = '#d99a45'
            bar_hatches[-1] = '///'
        bars = ax1.bar(year_counts.index, year_counts.values,
                      color=bar_colors, hatch=bar_hatches, alpha=0.85, edgecolor='#334155')
        ax1.set_title('Distribuição de registros por ano de publicação')
        ax1.set_xlabel('Ano de publicação')
        ax1.set_ylabel('Número de registros')
        ax1.tick_params(axis='x', rotation=45)

        # Add value labels on bars
        for bar, count in zip(bars, year_counts.values):
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                    f'{count}', ha='center', va='bottom', fontsize=9)

        # Cumulative chart
        cumulative = year_counts.cumsum()
        ax2.plot(cumulative.index, cumulative.values,
                marker='o', linewidth=2, markersize=6, color='darkred')
        ax2.fill_between(cumulative.index, cumulative.values, alpha=0.3, color='darkred')
        ax2.set_title('Distribuição cumulativa por ano')
        ax2.set_xlabel('Ano de publicação')
        ax2.set_ylabel('Número cumulativo de registros')
        ax2.tick_params(axis='x', rotation=45)

        if partial_year:
            cutoff_display = datetime.strptime(cutoff_date, '%Y-%m-%d').strftime('%d/%m/%Y')
            fig.text(
                0.5,
                0.01,
                f'* {ymax}: ano parcial; coleta até {cutoff_display}.',
                ha='center',
                va='bottom',
                fontsize=10,
                color='#8a5c1a',
            )
            plt.tight_layout(rect=(0, 0.045, 1, 1))
        else:
            plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.close()

        logger.info(f"Papers by year chart saved to {save_path}")
        return save_path

    def techniques_distribution(
        self,
        df: pd.DataFrame,
        save_path: Optional[Path] = None
    ) -> Path:
        """Create computational techniques distribution chart.

        Args:
            df: DataFrame with papers
            save_path: Path to save the plot

        Returns:
            Path to saved plot
        """
        if save_path is None:
            save_path = self.output_dir / "techniques_distribution.png"

        # Extract techniques
        techniques_data = []
        for _, row in df.iterrows():
            if pd.notna(row.get('comp_techniques')):
                techs = str(row['comp_techniques']).split(';')
                for tech in techs:
                    tech = tech.strip()
                    if tech:
                        techniques_data.append(tech)

        if not techniques_data:
            logger.warning("No computational techniques found")
            return save_path

        # Count techniques
        tech_counts = pd.Series(techniques_data).value_counts()

        # Limit to top 20 techniques for better visualization
        if len(tech_counts) > 20:
            top_20 = tech_counts.head(20)
            other_count = tech_counts.iloc[20:].sum()
            # Create new series with top 20 + "Outras"
            tech_counts = pd.concat([top_20, pd.Series({'Outras': other_count})])
            logger.info(f"Limiting technique visualization to top 20 (+ 'Outras' category with {other_count} papers)")

        # Create horizontal bar chart
        fig, ax = plt.subplots(figsize=(12, 8))

        colors = plt.cm.Set3(range(len(tech_counts)))
        bars = ax.barh(range(len(tech_counts)), tech_counts.values, color=colors)

        ax.set_yticks(range(len(tech_counts)))
        ax.set_yticklabels(tech_counts.index)
        ax.set_xlabel('Número de Artigos')
        ax.set_title('Distribuição de Técnicas Computacionais (Top 20)')

        # Add value labels
        for i, (bar, count) in enumerate(zip(bars, tech_counts.values)):
            ax.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height()/2,
                   f'{count}', ha='left', va='center', fontsize=10)

        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.close()

        logger.info(f"Techniques distribution chart saved to {save_path}")
        return save_path

    def database_coverage(
        self,
        df: pd.DataFrame,
        save_path: Optional[Path] = None
    ) -> Path:
        """Show snapshot provenance in one pie with exact counts and percentages.

        Args:
            df: DataFrame with papers
            save_path: Path to save the plot

        Returns:
            Path to saved plot
        """
        if save_path is None:
            save_path = self.output_dir / "database_coverage.png"

        if df.empty:
            logger.warning("No records available for database coverage")
            return save_path

        # Count by database
        db_counts = (df['database'].value_counts() if 'database' in df.columns
                     else pd.Series(dtype='int64'))

        missing = len(df) - int(db_counts.sum())
        if missing:
            db_counts.loc['Sem fonte registrada'] = db_counts.get('Sem fonte registrada', 0) + missing
        labels = []
        for database, count in db_counts.items():
            percentage = f'{100 * count / len(df):.1f}'.replace('.', ',')
            quantity = f'{count:,}'.replace(',', '.')
            name = {'crossref': 'Crossref', 'openalex': 'OpenAlex', 'semantic_scholar': 'Semantic Scholar', 'core': 'CORE'}.get(database, database)
            labels.append(f'{name}\n{quantity} ({percentage}%)')
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.pie(db_counts.values, labels=labels, startangle=90,
               colors=['#246b55', '#75a993', '#aac5df', '#d1b477', '#d3d3d3'],
               textprops={'fontsize': 16}, wedgeprops={'edgecolor': 'white', 'linewidth': 1.5})
        ax.set_aspect('equal')
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.close()

        logger.info(f"Database coverage chart saved to {save_path}")
        return save_path

    def below_cutoff_exploration(
        self,
        status_path: Optional[Path] = None,
        save_path: Optional[Path] = None
    ) -> Path:
        """Plot recorded outcomes of the exploration below the 4.0 cutoff.

        Each score band was examined with a different method (census, directed
        candidate review, stratified random sample), so the chart shows counts
        per outcome and names the method; it does not compare rates or project
        the directed review onto its band.

        Args:
            status_path: Path to ``selection_status_current.json``
            save_path: Path to save the plot

        Returns:
            Path to saved plot
        """
        import json

        if status_path is None:
            status_path = Path(__file__).resolve().parents[2] / "data" / "selection_status_current.json"
        if save_path is None:
            save_path = self.output_dir / "below_cutoff_exploration.png"

        rationale = json.loads(Path(status_path).read_text(encoding="utf-8"))["rationale"]
        bands = [
            ("census_3_75_to_3_95", "3,75 a 3,95", "censo dos {population}"),
            ("directed_3_50_to_3_74", "3,50 a 3,74", "{examined} escolhidos entre {population}\n(não representa a faixa)"),
            ("stratified_random_3_00_to_3_49", "3,00 a 3,49", "amostra aleatória de {examined}\nentre {population}"),
        ]
        outcomes = [
            ("eligible", "Elegíveis", "#246b55"),
            ("ineligible", "Inelegíveis", "#9e9e9e"),
            ("uncertain", "Incertos", "#d1b477"),
            ("not_retrieved", "Sem texto recuperado", "#aac5df"),
        ]

        labels = []
        rows = []
        for key, band, method in bands:
            entry = rationale[key]
            counts = [int(entry[outcome]) for outcome, _, _ in outcomes]
            if sum(counts) != int(entry["examined"]):
                raise ValueError(f"Outcome counts do not add up to examined records for {key}")
            labels.append(f"{band}\n{method.format(**entry)}")
            rows.append(counts)

        fig, ax = plt.subplots(figsize=(10, 4.8))
        y_positions = list(range(len(rows)))[::-1]
        lefts = [0] * len(rows)
        for index, (_, name, color) in enumerate(outcomes):
            values = [row[index] for row in rows]
            bars = ax.barh(y_positions, values, left=lefts, color=color,
                           edgecolor="white", linewidth=1.2, label=name)
            for bar, value in zip(bars, values):
                if value:
                    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_y() + bar.get_height() / 2,
                            str(value), ha="center", va="center", fontsize=11,
                            color="white" if color in ("#246b55", "#9e9e9e") else "black")
            lefts = [left + value for left, value in zip(lefts, values)]

        ax.set_yticks(y_positions)
        ax.set_yticklabels(labels)
        ax.set_xlabel("Registros examinados")
        ax.set_ylabel("Faixa de escore")
        ax.grid(axis="y", visible=False)
        ax.set_axisbelow(True)
        ax.legend(ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.18), frameon=False)
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.close()

        logger.info(f"Below-cutoff exploration chart saved to {save_path}")
        return save_path

    def relevance_score_distribution(
        self,
        df: pd.DataFrame,
        save_path: Optional[Path] = None
    ) -> Path:
        """Create relevance score distribution histogram.

        Args:
            df: DataFrame with papers
            save_path: Path to save the plot

        Returns:
            Path to saved plot
        """
        if save_path is None:
            save_path = self.output_dir / "relevance_distribution.png"

        if 'relevance_score' not in df.columns or df['relevance_score'].isna().all():
            logger.warning("No relevance scores found")
            return save_path

        scores = df['relevance_score'].dropna()

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

        # Histogram
        ax1.hist(scores, bins=20, alpha=0.7, color='lightcoral', edgecolor='black')
        ax1.axvline(scores.mean(), color='red', linestyle='--',
                   label=f'Média: {scores.mean():.2f}')
        ax1.axvline(scores.median(), color='blue', linestyle='--',
                   label=f'Mediana: {scores.median():.2f}')
        ax1.set_xlabel('Score de Relevância')
        ax1.set_ylabel('Frequência')
        ax1.set_title('Distribuição dos Scores de Relevância')
        ax1.legend()

        # Box plot
        ax2.boxplot(scores, vert=True, patch_artist=True,
                   boxprops=dict(facecolor='lightblue', alpha=0.7))
        ax2.set_ylabel('Score de Relevância')
        ax2.set_title('Box Plot dos Scores de Relevância')
        ax2.set_xticklabels(['Todos os Artigos'])

        # Add statistics text
        stats_text = f"""Estatísticas:
Min: {scores.min():.2f}
Max: {scores.max():.2f}
Média: {scores.mean():.2f}
Mediana: {scores.median():.2f}
Desvio Padrão: {scores.std():.2f}"""

        ax2.text(0.02, 0.98, stats_text, transform=ax2.transAxes,
                verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.close()

        logger.info(f"Relevance distribution chart saved to {save_path}")
        return save_path

    def selection_stages_funnel(
        self,
        df: pd.DataFrame,
        save_path: Optional[Path] = None,
        stats: Optional[Dict] = None
    ) -> Path:
        """Create selection stages funnel chart.

        Args:
            df: DataFrame with papers
            save_path: Path to save the plot
            stats: Optional pre-calculated PRISMA statistics

        Returns:
            Path to saved plot
        """
        if save_path is None:
            save_path = self.output_dir / "selection_funnel.png"

        if 'selection_stage' not in df.columns:
            logger.warning("No selection stage information found")
            return save_path

        # Use pre-calculated stats if available, otherwise calculate from DataFrame
        if stats:
            ident_count = int(stats.get('identification', len(df)))
            screened_count = int(stats.get('screening', ident_count))
            # Count of records retained by the operational prioritization stage.
            eligible_count = int(stats.get('eligibility', 0))
            included_count = int(stats.get('included', 0))
            logger.info(
                f"Funnel usando stats pré-calculados -> ident={ident_count}, triagem={screened_count}, "
                f"elegibilidade={eligible_count}, incluidos={included_count}"
            )
        else:
            # Fallback: calculate from DataFrame
            ident_count = int(len(df))
            stage_counts = df['selection_stage'].value_counts()
            included_count = int(stage_counts.get('included', 0))
            eligibility_only = int(stage_counts.get('eligibility', 0))
            screening_only = int(stage_counts.get('screening', 0))

            # The legacy ``eligibility`` stage plus included records forms the
            # count submitted to operational prioritization.
            eligible_count = eligibility_only + included_count
            screened_count = screening_only if screening_only > 0 else ident_count

            logger.info(
                f"Funnel calculado do DataFrame -> ident={ident_count}, triagem={screened_count}, "
                f"elegibilidade={eligible_count}, incluidos={included_count}"
            )

        # PRISMA funnel stages (sempre mostrar as 4 etapas)
        funnel_stages = [
            ('Identificação', max(0, ident_count), '#E8F4FD'),
            ('Triagem', max(0, screened_count), '#B3E5FC'),
            ('Priorização operacional', max(0, eligible_count), '#81C784'),
            ('Registros retidos', max(0, included_count), '#4CAF50')
        ]

        if stats and 'reports_sought' in stats:
            funnel_stages = [
                ('Identificação', int(stats['identification']), '#E8F4FD'),
                ('Após deduplicação', int(stats['screening']), '#B3E5FC'),
                ('Priorização por relevância', int(stats['prioritization']), '#81C784'),
                ('Lista preliminar', int(stats['shortlisted']), '#66BB6A'),
                ('Estudos analisados', int(stats['included']), '#4CAF50'),
            ]

        stages = [name for name, _, _ in funnel_stages]
        counts = [count for _, count, _ in funnel_stages]
        colors = [color for _, _, color in funnel_stages]

        labels = [f'{stage}\n(n={count:,})'.replace(',', '.') for stage, count in zip(stages, counts)]

        fig, ax = plt.subplots(figsize=(12, 8))

        # Usar valor mínimo visual para zero para a barra aparecer (ex.: 1% do máximo)
        max_count = max(counts) if counts else 1
        plot_counts = [c if c > 0 else max_count * 0.01 for c in counts]

        # Create funnel effect
        y_positions = list(range(len(stages)))
        bars = ax.barh(y_positions, plot_counts, color=colors, alpha=0.8, edgecolor='black')

        ax.set_yticks(y_positions)
        ax.set_yticklabels(labels, fontsize=18)
        ax.set_xlabel('Número de registros')

        # Add value labels
        counts_max = max(counts) if counts else 1
        for bar, count in zip(bars, counts):
            ax.text(
                min(bar.get_width(), counts_max) + counts_max * 0.01,
                bar.get_y() + bar.get_height() / 2,
                f'{count:,}'.replace(',', '.'),
                ha='left',
                va='center',
                fontsize=18,
                fontweight='bold',
            )

        # Invert y-axis to show funnel top-to-bottom
        ax.invert_yaxis()

        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.close()

        logger.info(f"Selection funnel chart saved to {save_path}")
        return save_path

    def generate_all_visualizations(
        self,
        df: pd.DataFrame,
        stats: Optional[Dict] = None
    ) -> List[Path]:
        """Generate all standard visualizations.

        Args:
            df: DataFrame with papers
            stats: PRISMA statistics

        Returns:
            List of paths to generated visualizations
        """
        logger.info("Generating all visualizations...")

        generated_files = []

        try:
            # PRISMA flow (requires stats)
            if stats:
                generated_files.append(self.prisma_flow_diagram(stats))

            # Papers by year
            generated_files.append(self.papers_by_year(df))

            # Techniques distribution
            generated_files.append(self.techniques_distribution(df))

            # Database coverage
            generated_files.append(self.database_coverage(df))

            # Relevance scores
            generated_files.append(self.relevance_score_distribution(df))

            # Below-cutoff exploration (recorded outcomes)
            generated_files.append(self.below_cutoff_exploration())

            # Selection funnel (pass stats if available)
            generated_files.append(self.selection_stages_funnel(df, stats=stats))

        except Exception as e:
            logger.error(f"Error generating visualizations: {e}")

        logger.info(f"Generated {len(generated_files)} visualizations in {self.output_dir}")
        return generated_files
