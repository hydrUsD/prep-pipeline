# Skill- & Tool-Routing

Wie bei **jedem** Lauf die best-passenden Skills/Tools aus `academic-research` und `education-agent-skills` ausgewählt werden. Dieses Routing ist verpflichtend (Grundprinzip 1) und läuft in Phase 1; bei einem Richtungswechsel in Phase 2/3 wird es erneut angewandt.

## Die vier Routing-Regeln

1. **Vollständig sichten.** Den gesamten Katalog beider Plugins durchgehen — Skills **und** Tools/Skripte. Die Skill-Beschreibungen stehen im Session-Skill-Verzeichnis; nicht raten, sondern an den Beschreibungen abgleichen.
2. **Perfekt passend schlägt zweckentfremdet.** Gibt es einen Skill/Workflow, der die Aufgabe direkt trifft, wird dieser genommen — niemals stattdessen ein Tool aus einem fremden Workflow umgebogen. Zweckentfremden ist erlaubt, **wenn** kein passender Skill existiert (z. B. einen Paper-Review-Skill nutzen, um die Korrektheit von Übungslösungen zu prüfen).
3. **Auswahl begründen.** Dem Nutzer nennen, welche Skills/Tools gewählt wurden und warum — und welche bewusst verworfen wurden.
4. **Bei Mehrdeutigkeit fragen.** Ist unklar, welcher von mehreren Kandidaten passt oder ob ein Zweckentfremden gewollt ist, über AskUserQuestion (mit Empfehlung) klären.

## Fehlende Plugins

Beide Plugins sind empfohlen, aber nicht zwingend. Ist eines (oder beide) nicht installiert:

1. Dem Nutzer **einmal** in Phase 1 sagen, welches Plugin fehlt und wofür es genutzt würde; auf die Installationsanleitung in der README verweisen. Nicht selbst installieren.
2. Mit dem weiterarbeiten, was vorhanden ist: andere installierte Skills, WebSearch, Code-Ausführung, Modellwissen. Nie so tun, als sei ein nicht installierter Skill benutzt worden.
3. In `00_auftrag.md` festhalten, welcher Skill wodurch ersetzt wurde. Entscheidungs- und Qualitäts-Gates gelten unverändert.

## Katalog `academic-research` (Skills)

| Skill | Einsatz |
|---|---|
| `literature-survey` | Themenfeld-Recherche, aktueller Stand, Forschungslücken — Kern für technische Deep-Dives. |
| `paper-triggered-survey` | Ausgehend von einem konkreten Paper/Quelle die Landschaft erschließen. |
| `survey-writing` | Taxonomie + strukturierte Übersicht eines Feldes schreiben. |
| `idea-to-proposal` | Strukturieren+Bewerten+Verfeinern einer Idee — Vorbild für jede mehrstufige Bewertungs-Pipeline. |
| `paper-reviewing` | Strenge Begutachtung — **zweckentfremdbar** zur Korrektheits-/Qualitätsprüfung beliebiger Deliverables. |
| `paper-polishing` | Feedback/Überarbeitung von Texten — für Berichte, Anschreiben, Briefings. |
| `citation-assistant` | Belege/Quellen sauber einfügen — für faktentreue Materialien. |
| `rebuttal` | Argumentativ auf Einwände antworten — **zweckentfremdbar** für Bewerbungs-/Verteidigungs-Szenarien. |
| `poster-slides-maker` | Folien/Poster aus Inhalten — für Pitch-Deep-Dives und Vorträge. |
| `homework-machine` | End-to-end-Aufgabenbearbeitung (Recherche→Code→Report) — Muster für vollständige Deliverable-Pipelines. |

**Tools/Skripte (`lib/` bzw. `scripts/`):** `paper_search.py` (arXiv + Semantic Scholar + DBLP), `bibtex_utils.py` (BibTeX holen/zusammenführen/prüfen), `translate_roundtrip.py` (Paraphrasieren, macOS).

## Katalog `education-agent-skills` (Skills)

Sehr umfangreich (165 Skills, Stand v3.2.0). **Nicht** alle aufzählen — stattdessen die Beschreibungen im Session-Skill-Verzeichnis nach Aufgabe scannen. Grobe Cluster zur Orientierung:

- **Lernplanung & Wiederholung:** `spaced-practice-scheduler`, `interleaving-unit-planner`, `backwards-design-unit-planner`, `goal-setting-protocol-designer`, `srl-session-wrapper`, `study-strategy-selector`.
- **Übung & Abruf:** `retrieval-practice-generator`, `practice-problem-sequence-designer`, `worked-example-fading-designer`, `worked-example-to-problem-solving-transition-designer`, `erroneous-example-designer`, `elaborative-interrogation-generator`.
- **Tutoring & Verständnis:** `socratic-questioning-sequence-generator`, `explain-first-interrogator`, `retrieve-first-gate`, `teach-back-evaluator`, `self-explanation-prompt-designer`, `progressive-hint-ladder`, `adaptive-hint-sequence-designer`, `transfer-bridge`, `stuck-and-error-diagnosis-coach`.
- **Diagnose & Lücken:** `error-analysis-protocol`, `gap-analysis-from-student-work`, `hinge-question-designer`, `confidence-calibration-check`, `unassisted-evidence-checkpoint`.
- **Qualität & Validität (für das Qualitäts-Gate):** `assessment-validity-checker`, `criterion-referenced-rubric-generator`, `single-point-rubric-designer`, `feedback-quality-analyser`, `cross-cultural-task-validity-checker`, `cognitive-load-analyser`.
- **Diskurs & Argumentation (z. B. Bewerbung/Pitch):** `discussion-protocol-selector`, `dialogic-teaching-move-generator`, `argument-structure-scaffold-generator`, `critical-thinking-task-designer`, `self-efficacy-builder-sequence`.
- **AI-Literacy & Quellenkritik:** `source-credibility-evaluation-protocol`, `ai-hallucination-fact-check-protocol`, `ai-claim-checker`.

## Routing-Tabelle nach Aufgaben-Archetyp

| Archetyp | Recherche/Planung | Erstellung | Qualitäts-Gate |
|---|---|---|---|
| **Klausur/Prüfung (Wissen+Anwendung)** | `spaced-practice-scheduler`, `study-strategy-selector`, `interleaving-unit-planner` | `practice-problem-sequence-designer`, `retrieval-practice-generator`, `worked-example-fading-designer`, `lernmaterial` (Karten/Probeklausur) | `assessment-validity-checker`, `criterion-referenced-rubric-generator`, empirische Verifikation |
| **Konzept-Verständnis / Tutoring** | `study-strategy-selector` | `socratic-questioning-sequence-generator`, `self-explanation-prompt-designer`, `progressive-hint-ladder`, `transfer-bridge` | `feedback-quality-analyser` |
| **Technischer Deep-Dive / Pitch** | `literature-survey`, `paper-triggered-survey`, `paper_search.py`, WebSearch | `poster-slides-maker`, `survey-writing`, `docx`/`pptx` | `paper-reviewing` (zweckentfremdet), `source-credibility-evaluation-protocol` |
| **Bewerbungsvorbereitung** | `study-strategy-selector`, WebSearch (Firma/Rolle) | `argument-structure-scaffold-generator`, `dialogic-teaching-move-generator` (Mock-Interview), `discussion-protocol-selector` | `feedback-quality-analyser`, `rebuttal` (zweckentfremdet) |
| **Bericht/Schreiben** | `literature-survey`, `citation-assistant` | `docx`, `paper-polishing` | `paper-polishing`, `paper-reviewing` |

> Diese Tabelle ist Startpunkt, kein Korsett. Immer am konkreten Auftrag prüfen, ob ein spezifischerer Skill existiert, und die Auswahl begründen.

## Erstellungs-Skills außerhalb der beiden Plugins

Für die eigentliche Material-Produktion zusätzlich nutzbar (in Phase 3), **sofern installiert** — sonst das Material direkt als HTML/Markdown erstellen: `lernmaterial` (interaktive Karteikarten/Übungen/Probeklausur), `docx`, `pptx`, `xlsx`, `pdf`, `theme-factory`, sowie `WebSearch`/`web_fetch` und `Bash` zur empirischen Verifikation (Code ausführen, Abfragen/Berechnungen gegen echte Daten prüfen).
