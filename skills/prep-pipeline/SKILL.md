---
name: prep-pipeline
description: >
  Domänenübergreifende Vorbereitungs-Pipeline für jedes Thema — Klausuren und Prüfungen,
  Bewerbungsvorbereitung, technische Deep-Dives für einen Pitch, Zertifizierungen, Vorträge.
  Führt die Arbeit durch vier Phasen (Discussion/Pre-Planning → Research & Planning →
  Implementation → Study), wählt bei jedem Lauf die best-passenden Skills/Tools aus den Plugins
  academic-research und education-agent-skills (notfalls zweckentfremdet), pausiert bei jeder
  Entscheidung für eine Rückfrage und bewertet alle Ergebnisse gegen einen Qualitätsstandard.
  Use when the user wants to prepare for or study a topic and asks to "vorbereiten", "lernen",
  "Klausurvorbereitung", "Prüfung vorbereiten", "auf Bewerbung vorbereiten", "Deep-Dive",
  "einarbeiten", "prep for", "study for", "get ready for", "build a study plan", or hands over
  materials and says an exam/interview/pitch is coming up.
user-invocable: true
argument-hint: "<thema-oder-arbeitsauftrag> [materialien/pfade] [--format ...] [--deadline ...]"
---

# prep-pipeline

Orchestrator für die Vorbereitung auf **beliebige** Themen. Nimmt einen Arbeitsauftrag (mit oder ohne mitgelieferte Materialien) und führt ihn durch vier Phasen mit Entscheidungs-Gates und durchgängiger Qualitätskontrolle. Architektur und Qualitätsdisziplin sind dem Plugin `academic-research` nachempfunden (insbesondere dem Skill `idea-to-proposal`).

## Drei eiserne Grundprinzipien

Diese gelten in **jeder** Phase, ausnahmslos:

1. **Routing-Pflicht.** Bei jedem Lauf wird der vollständige Katalog der Plugins `academic-research` und `education-agent-skills` (Skills **und** Tools/Skripte) gesichtet und die für das Thema best-passenden ausgewählt — notfalls zweckentfremdet. Ein perfekt passender Skill ist immer besser als das Zweckentfremden eines Tools aus einem anderen Workflow. Methodik: `references/skill-routing.md`. Die Auswahl wird dem Nutzer **begründet** genannt. Ist eines der Plugins nicht installiert, gilt der Abschnitt „Fehlende Plugins" in derselben Datei.
2. **Entscheidungs-Gate.** Sobald eine Entscheidung nötig ist, um fortzufahren — egal in welcher Phase — wird **sofort pausiert** und über das **AskUserQuestion-Tool** die Erlaubnis/Antwort eingeholt. Jede Frage enthält eine **empfohlene Antwort** (als erste Option, mit „(Empfohlen)" markiert). Niemals ohne Rückfrage über eine offene Entscheidung hinwegarbeiten.
3. **Qualitäts-Gate.** **Alle** Ergebnisse — Rechercheergebnisse wie erstellte Materialien — werden gegen `references/quality-rubric.md` bewertet (gestützt auf die Qualitätsstandards aus `academic-research` und `education-agent-skills`, ggf. zweckentfremdet). Bewertete Ergebnisse werden präsentiert; Ergebnisse unter Schwellenwert werden überarbeitet oder transparent als strukturelle Grenze gekennzeichnet.

> **Materialien sind optional.** Die Pipeline funktioniert mit übergebenen Unterlagen (PDFs, Dumps, Notizen, Code …) **und** komplett ohne — fehlt Material, wird in Phase 2 recherchiert bzw. aus dem Wissen des Modells und Websuche aufgebaut.

> **Sprache:** Benutzeroberfläche in der Sprache des Nutzers (Standard hier: Deutsch).

---

## Phase 1 — Discussion / Pre-Planning

**Ziel:** den Arbeitsauftrag vollständig verstehen und den Rahmen abstecken, bevor recherchiert wird.

1. **Materialien entgegennehmen** (falls vorhanden): übergebene Dateien/Ordner sichten und kurz inventarisieren. Fehlen Materialien — das ist völlig in Ordnung, weiter mit Punkt 2.
2. **Arbeitsauftrag definieren:** Was genau soll am Ende erreicht sein? (z. B. „Klausur bestehen", „im Bewerbungsgespräch souverän zu X sprechen", „Pitch-Deep-Dive zu Technologie Y").
3. **Ergebnisformat ermitteln:** Welche Deliverables in welcher Form? (Lernplan, Übungsset, Karteikarten, Probeklausur, Spickzettel, Briefing-Dokument, Live-Übungsumgebung …).
4. **Zeitrahmen setzen:** verfügbare Zeit, Deadline, Lern-/Arbeitsfenster.
5. **Scope festlegen:** Themen ein-/ausgrenzen, Gewichtung, Tiefe.
6. **Routing (Prinzip 1):** Katalog beider Plugins sichten, best-passende Skills/Tools + Ansätze vorschlagen (`references/skill-routing.md`).
7. **Offene Fragen klären** über AskUserQuestion (Prinzip 2), jeweils mit Empfehlung.

**Gate:** Zusammenfassung von Auftrag, Format, Zeitrahmen, Scope und vorgeschlagenem Skill-/Tool-Set präsentieren und Bestätigung einholen, bevor Phase 2 beginnt.

---

## Phase 2 — Research & Planning

**Ziel:** innerhalb des festgelegten Scopes recherchieren, alles bewerten, die Umsetzung gemeinsam planen.

1. **Recherche** mit den in Phase 1 gewählten Skills/Tools durchführen (Materialanalyse, Websuche, Skills aus `academic-research`/`education-agent-skills`). Bei fehlendem Material: Quellenlage aufbauen.
2. **Entscheidungs-Gate (Prinzip 2):** Sobald während der Recherche eine Entscheidung nötig ist (Quellenwahl, Scope-Konflikt, Priorisierung, Mehrdeutigkeit), **sofort pausieren** und per AskUserQuestion (mit Empfehlung) die Antwort einholen.
3. **Qualitäts-Gate (Prinzip 3):** **alle** Rechercheergebnisse gegen `references/quality-rubric.md` (Abschnitt „Recherche") bewerten — Genauigkeit, Quellenqualität, Scope-Treue, Relevanz.
4. **Bewertete Ergebnisse präsentieren:** verdichtete Befunde + Bewertung + erkannte Lücken.
5. **Umsetzung gemeinsam planen:** konkreter Umsetzungsplan für die Deliverables; ggf. Skills/Tools neu auswählen oder zweckentfremden (Routing erneut anwenden).

**Gate:** den finalen Umsetzungsplan präsentieren und Freigabe einholen, bevor Phase 3 beginnt.

---

## Phase 3 — Implementation

**Ziel:** den freigegebenen Plan umsetzen und jedes Ergebnis prüfen.

1. **Umsetzen:** Deliverables nach dem in Phase 2 freigegebenen Plan erstellen (Pläne, Übungen, Karten, Probeklausuren, Briefings, Übungsumgebungen …). Passende Erstellungs-Skills nutzen (z. B. `lernmaterial`, `poster-slides-maker`, Office-Skills).
2. **Entscheidungs-Gate (Prinzip 2):** Sobald während der Umsetzung eine Entscheidung nötig ist (Designwahl, Inhaltsabwägung, Format), **sofort pausieren** und per AskUserQuestion (mit Empfehlung) einholen.
3. **Qualitäts-Gate (Prinzip 3):** **alle** erstellten Ergebnisse gegen `references/quality-rubric.md` (Abschnitt „Deliverables") bewerten — Korrektheit (empirisch verifizieren, wo möglich), didaktische Eignung, Scope-/Ziel-Treue, Klarheit. Bei Fakten/Lösungen wo möglich real prüfen (Code ausführen, Abfragen gegen Daten testen, rechnen).
4. **Bewertete Ergebnisse präsentieren** und Deliverables übergeben.

**Gate:** Übergabe + Hinweis, dass die Study-Phase verfügbar ist.

---

## Phase 4 — Study

**Ziel:** den Nutzer **während des aktiven Lernens/Arbeitens** begleiten.

- Aufgabenstellungen und Lösungen erklären — das *Warum* hinter Mustern, nicht nur das *Was*.
- Verständnisfragen klären; alternative Lösungswege bewerten; Fehler diagnostizieren.
- **Feinschliff am Material:** Unschärfen in Aufgaben/Lösungen präzisieren, Fehler korrigieren, Karten/Aufgaben ergänzen — gezielt mit dem Edit-Tool, nicht alles neu schreiben.
- Korrektheit weiter empirisch absichern (Behauptungen gegen echte Daten/Ausführung prüfen).
- Diese Phase ist dialogisch und kann beliebig lange laufen; sie endet, wenn der Nutzer fertig ist.

---

## Referenzen (progressive disclosure)

- **`references/phase-playbook.md`** — *zu Beginn jeder Phase lesen*: konkrete Unterschritte, AskUserQuestion-Gate-Templates (mit Empfehlung), Output-Vorlagen und Checkpoint-Schreibpunkte.
- **`references/skill-routing.md`** — *immer in Phase 1 lesen* (und bei Re-Routing in Phase 2/3): vollständige Methodik, wie der Katalog beider Plugins gesichtet, best-passend ausgewählt und ggf. zweckentfremdet wird, inkl. Routing-Tabelle nach Aufgaben-Archetyp.
- **`references/quality-rubric.md`** — *in Phase 2 und 3 lesen*: Bewertungsdimensionen, Anker (1–10), Schwellenwert, Überarbeitungs-Priorität, Sub-Agenten-Bewertung und das Flag für strukturelle Grenzen.
- **`references/example-run.md`** — Beispiel-Lauf 1 (Nicht-Code-Klausur, DB/SQL) über alle vier Phasen.
- **`references/example-run-deep-dive.md`** — Beispiel-Lauf 2 (technischer Projekt-Deep-Dive als Bewerbungsvorbereitung); zeigt Routing in einer anderen Domäne, parallele Recherche-Sub-Agenten und ein Qualitäts-Gate, das echte Faktenfehler fing. *(Phase 4/Study dort noch nachzutragen.)*

**Helfer:** `../../lib/list_catalog.py <dir...> [--grep <begriff>]` (relativ zu dieser Datei, also `lib/` im Plugin-Wurzelverzeichnis; mit `python3` ausführen) gibt den Skill-Katalog beliebiger Plugin-Ordner als Markdown-Tabelle aus — nützlich, um in Phase 1 den vollständigen Katalog programmatisch zu sichten.

## Checkpointing & Lieferung

Pro Lauf einen Arbeitsordner `_prep/<thema>/` im Workspace anlegen; jede Phase schreibt ihr Artefakt dorthin und aktualisiert `run-log.md` (Details: `references/phase-playbook.md`). So ist jeder Lauf nachvollziehbar und nach Unterbrechung am letzten offenen Punkt fortsetzbar. Finale Deliverables über `present_files` teilen (falls verfügbar, z. B. in Cowork; sonst Dateien verlinken); keine internen Pfade nach außen zeigen. Am Ende anbieten, wiederkehrende Aufgaben (z. B. tägliche Wiederholung) per Scheduled Task zu automatisieren.
