import { existsSync, readFileSync } from 'node:fs'
import { resolve } from 'node:path'
import { deckValidationErrors } from './deck-standards.mjs'

const presentationPath = resolve(import.meta.dirname, 'slides.md')
const stylesPath = resolve(import.meta.dirname, 'styles', 'index.css')
const summaryPath = resolve(import.meta.dirname, '..', 'research', 'exports', 'reports', 'summary.json')
const slides = readFileSync(presentationPath, 'utf8')
const css = readFileSync(stylesPath, 'utf8')
const expectedSlideCount = 24
const slideSeparatorCount = (slides.match(/^---\r?$/gm) || []).length
const slideCount = slideSeparatorCount / 2
const summaryText = readFileSync(summaryPath, 'utf8').replace(
  /:\s*(?:NaN|Infinity|-Infinity)(?=\s*[,}])/g,
  ': null',
)
const summary = JSON.parse(summaryText)
const prisma = summary.statistics.prisma

const formatInteger = (value) => value.toLocaleString('pt-BR')
const requiredStatements = [
  formatInteger(prisma.identification),
  formatInteger(prisma.duplicates_removed),
  formatInteger(prisma.screening),
  formatInteger(prisma.screening_excluded),
  formatInteger(prisma.eligibility),
  formatInteger(prisma.eligibility_excluded),
  formatInteger(prisma.included),
  formatInteger(summary.statistics.databases.semantic_scholar),
  formatInteger(summary.statistics.databases.openalex),
  formatInteger(summary.statistics.databases.crossref),
  formatInteger(summary.statistics.databases.core),
  '17',
  '1',
  '2015–2026',
  '72',
  '/images/prisma_flow.png',
  // OE1 typology (Tabela 2 do TCC) and the practical 4,0 cutoff statement.
  'Predição/classificação',
  'Corte 4,0: escolha prática, sem calibração',
  'Os registros abaixo do corte não foram avaliados quanto à elegibilidade',
  'podem conter estudos elegíveis',
  'os resultados representam os registros de maior escore',
  '0,30–0,90',
  'Como estruturar uma especificação técnica e pedagógica de protótipo para apoiar a interpretação docente da aprendizagem matemática a partir das evidências e técnicas computacionais identificadas na literatura?',
  'Q1–Q5 variam por categoria',
  'F07 · registro e exportação',
]

const requiredTemplateMarkers = [
  'tcc-challenge-layout',
  'tcc-objective-layout',
  'tcc-question-grid',
  'tcc-mission-layout',
  'tcc-objective-roadmap',
  'tcc-search-layout',
  'tcc-source-grid',
  'tcc-retained-layout',
  'tcc-typology-layout',
  'tcc-reporting-layout',
  'tcc-axes-grid',
  'tcc-chain',
  'tcc-architecture-layout',
  'tcc-output-card',
  'tcc-rules-layout',
]

const forbiddenClaims = [
  '9.431',
  '9,431',
  '2.517',
  '2,517',
  '6.914',
  '6,914',
  '1.883',
  '1,883',
  '23 candidatos',
  '7 overrides',
  '6918',
  'nova rodada',
  'falsos positivos',
  'O destino dos 18 registros',
  'Fluxo da seleção original sob corte 4,0',
  'tcc-funnel-layout',
  '13 de 45',
  '29 de 54',
  '5 de 30',
  '13/45',
  '29/54',
  '5/30',
  '13 of 45',
  '29 of 54',
  '5 of 30',
  'below_cutoff_exploration.png',
]

const missing = requiredStatements.filter((statement) => !slides.includes(statement))
const missingTemplateMarkers = requiredTemplateMarkers.filter((marker) => !slides.includes(marker))
const forbidden = forbiddenClaims.filter((statement) => slides.includes(statement))
const repositoryUrl = 'https://github.com/thalesfb/ccw'
const designErrors = deckValidationErrors({
  slides,
  css,
  assetPaths: [
    'public/branding/ifc-campus-videira-horizontal.png',
    'public/branding/ccw-repository-qr.svg',
  ].filter((path) => existsSync(resolve(import.meta.dirname, path))),
  repositoryUrl,
})

if (!Number.isInteger(slideCount) || slideCount !== expectedSlideCount) {
  console.error(`Presentation slide count: expected ${expectedSlideCount}, found ${slideCount}`)
}
if (missing.length || missingTemplateMarkers.length || forbidden.length || designErrors.length || slideCount !== expectedSlideCount) {
  if (missing.length) console.error(`Missing current presentation statements: ${missing.join(', ')}`)
  if (missingTemplateMarkers.length) console.error(`Missing TCC template structures: ${missingTemplateMarkers.join(', ')}`)
  if (forbidden.length) console.error(`Forbidden historical/internal claims: ${forbidden.join(', ')}`)
  if (designErrors.length) console.error(`Presentation design contract: ${designErrors.join(' | ')}`)
  process.exit(1)
}

console.log(`PASS: presentation reconciled with summary.json (${formatInteger(prisma.included)} retained records).`)
