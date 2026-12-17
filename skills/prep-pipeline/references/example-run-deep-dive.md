# Beispiel-Lauf 2: Technischer Deep-Dive für ein Bewerbungsgespräch

Domäne: **technischer Deep-Dive eines eigenen Projekts als Interview-Vorbereitung** (Nicht-Schule, code-lastig). Zeigt Routing in einer ganz anderen Domäne, parallele Recherche-Sub-Agenten und ein Qualitäts-Gate, das echte Faktenfehler gefangen hat.

> ⚠️ **Status: unvollständig — Phase 4 (Study) noch nicht durchgeführt.** Dieser Lauf wurde durch Phase 1–3 geführt; das Mock-Interview (Study-Phase) wurde bewusst auf einen späteren Zeitpunkt verschoben. **Nachzutragen:** der Live-Mock-Interview-Durchlauf inklusive Feedback und die daraus folgenden Verfeinerungen am Material. Dieser Abschnitt ist nach Durchführung hier zu ergänzen.

## Ausgangslage
Nutzer hat ein Bewerbungsgespräch für eine Entwicklerstelle und will souverän über Entwicklung und Entscheidungen eines eigenen Projekts sprechen (Full-Stack-Web-App). Materialien: das echte Repo samt Commit-Historie und Strategie-Docs. Kein fester Gesprächstermin. *(Angaben anonymisiert.)*

## Phase 1 — Discussion / Pre-Planning
- **Projektzugriff** über Ordnerfreigabe; Material gesichtet (README, docs/, .planning/, package.json, git log).
- **Gate (AskUserQuestion, mit Empfehlung):** Deliverables = Q&A-Briefing + Architektur-/Decision-Log + Mock-Interview & Karten + STAR-Stories; Schwerpunkt = breit; Sprache = Deutsch mit englischen Fachbegriffen. Begriff „STAR-Stories" auf Nachfrage erklärt, dann bestätigt.
- **Routing:** Archetyp „technischer Deep-Dive + Bewerbung" → keine externe Literaturrecherche, sondern eigene Docs/Code tief lesen und Entscheidungen unter Druck testen. Gewählt: `argument-structure-scaffold-generator`, `rebuttal` (zweckentfremdet zum Verteidigen), `dialogic-teaching-move-generator` (Mock), Erstellung via `lernmaterial`/Markdown, Qualitäts-Gate via `paper-reviewing` (zweckentfremdet) + Code-Checks.
- Checkpoint: `00_auftrag.md`, `run-log.md`.

## Phase 2 — Research & Planning
- **Zwei parallele Sub-Agenten:** (A) Entscheidungs-/Doku-Extraktion → Entscheidungs-Inventar; (B) empirische Code-Verifikation → prüft jede Doku-Aussage gegen den echten Code (Datei:Zeile).
- **Qualitäts-Gate (A):** Doku-Aussagen gegen Code gegengeprüft; mehrere **ehrliche Lücken** aufgedeckt (README- vs. Planning-Status, fehlende Migration, Designsystem-Farb-Widerspruch) — diese werden gezielt zu *proaktiven Talking-Points*.
- Konsolidiert in `10_recherche.md`. **Gate:** Umsetzungsplan freigegeben.

## Phase 3 — Implementation
- **Erstellt:** Decision-Log, Q&A-Briefing, STAR-Stories (Markdown), Karteikarten (HTML), Mock-Interview-Skript (Markdown).
- **Sub-Agenten-Bewertung (Qualitäts-Gate):** unabhängiger Review gegen den echten Code fand **zwei echte Faktenfehler** (ein falsch beschriebener ID-Seed; eine nicht verifizierbare Testzahl) → korrigiert. Alle übrigen technischen Aussagen belegt.
- **Gate:** Deliverables übergeben.

## Phase 4 — Study
**Noch offen** (siehe Status-Hinweis oben). Vorbereitet: Mock-Interview-Skript mit Frage-Runden. Durchführung: Live-Mock + Feedback + Materialverfeinerung — nachzutragen.

## Lehren für die Pipeline
1. **Domänen-Transfer bestätigt:** dieselbe Pipeline trägt von einer Nicht-Code-Klausur (Beispiel-Lauf 1) bis zu einem code-lastigen Projekt-Deep-Dive — nur das Routing wählt andere Skills.
2. **Sub-Agenten fangen echte Fehler:** das unabhängige Review-Gate hat zwei Aussagen widerlegt, die plausibel klangen, aber so nicht im Code standen — genau der Wert empirischer Verifikation.
3. **Ehrliche Lücken sind ein Asset:** im Interview-Kontext werden dokumentierte Schwachstellen zu souveränen, proaktiven Talking-Points.
4. **Checkpointing erlaubt das saubere Aufschieben einer Phase** (hier Phase 4) ohne Kontextverlust — `run-log.md` hält den offenen Punkt fest.
