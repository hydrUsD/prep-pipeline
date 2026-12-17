# Phasen-Playbook

Konkrete Durchführung jeder Phase: Unterschritte, Gate-Frage-Templates (AskUserQuestion mit Empfehlung), Output-Vorlagen und Checkpoint-Schreibpunkte. Dieses Playbook konkretisiert die `SKILL.md`; bei Konflikt gilt die `SKILL.md`.

## Arbeitsordner & Checkpointing

Zu Beginn von Phase 1 einen Arbeitsordner im Workspace des Nutzers anlegen: `_prep/<thema-kebab>/`. Jede Phase schreibt ihr Artefakt dorthin und aktualisiert das Verlaufs-Log. So ist jeder Lauf nachvollziehbar und nach Unterbrechung fortsetzbar.

```
_prep/<thema>/
├── run-log.md          # Verlaufs-/Checkpoint-Log (Phase, Entscheidungen + Antworten, Zeit)
├── 00_auftrag.md       # Phase 1: Auftrag, Format, Zeitrahmen, Scope, gewählte Skills/Tools
├── 10_recherche.md     # Phase 2: Befunde + Bewertung
├── 20_plan.md          # Phase 2: freigegebener Umsetzungsplan
└── <deliverables>      # Phase 3: die erstellten Materialien (oder in Projektordner)
```

**run-log.md** — nach jedem Gate eine Zeile ergänzen:
```
## <ISO-Zeit> — Phase <n>: <Ereignis>
Entscheidung: <Frage> → Antwort: <gewählte Option>
Status: <offen/abgeschlossen>
```
Bei Wiederaufnahme zuerst `run-log.md` lesen und am letzten offenen Punkt fortsetzen.

---

## Phase 1 — Discussion / Pre-Planning

**Schritte**
1. Übergebene Materialien sichten und in `00_auftrag.md` inventarisieren (Datei → 1-Satz-Inhalt). Kein Material? Überspringen.
2. `references/skill-routing.md` lesen und Katalog beider Plugins sichten.
3. Offene Punkte über **ein** AskUserQuestion-Bündel klären (Auftrag, Format, Zeitrahmen, Scope) — jede Frage mit empfohlener Erstoption.
4. `00_auftrag.md` füllen und `run-log.md` anlegen.
5. **Gate:** Zusammenfassung + vorgeschlagenes Skill-/Tool-Set präsentieren, Freigabe einholen.

**Gate-Frage-Template (Phase 1)** — typische Felder:
- *Ergebnisformat?* Optionen z. B. „Lernplan + Übungsset (Empfohlen)", „nur Briefing-Dokument", „Karteikarten/Probeklausur", „Live-Übungsumgebung".
- *Zeitrahmen?* z. B. „Heute + morgen je X h (Empfohlen)", „nur ein Block", „offen".
- *Scope-Tiefe?* z. B. „Klausur-fokussiert, Randthemen raus (Empfohlen)", „breit/vollständig".

**Output-Vorlage `00_auftrag.md`**
```markdown
# Auftrag: <thema>
- Ziel: <was am Ende erreicht sein soll>
- Deliverables: <liste>
- Zeitrahmen: <…>
- Scope (drin): <…>  | Scope (raus): <…>
- Gewählte Skills/Tools: <skill → wofür>  | Verworfen: <skill → warum>
- Offene Annahmen: <…>
```

---

## Phase 2 — Research & Planning

**Schritte**
1. Recherche mit den gewählten Skills/Tools im Scope durchführen. Bei umfangreicher Recherche **Sub-Agenten** parallel einsetzen (z. B. einer pro Teilthema), Ergebnisse zusammenführen.
2. **Sofort pausieren**, sobald eine Entscheidung den Fortgang blockiert → AskUserQuestion (mit Empfehlung). In `run-log.md` protokollieren.
3. **Qualitäts-Gate:** alle Befunde gegen `references/quality-rubric.md` (Abschnitt A) bewerten; wo möglich empirisch verifizieren.
4. Befunde + Bewertung in `10_recherche.md` schreiben und präsentieren.
5. Umsetzung gemeinsam planen → `20_plan.md`; ggf. Routing erneut anwenden.
6. **Gate:** Plan präsentieren, Freigabe einholen.

**Entscheidungs-Gate-Template (Phase 2/3, generisch)**
```
Frage: <konkrete Entscheidung>
Optionen:
  - <Empfehlung> (Empfohlen) — <Begründung/Trade-off>
  - <Alternative A> — <…>
  - <Alternative B> — <…>
```
Immer die empfohlene Option zuerst und als solche markiert.

**Output-Vorlage `10_recherche.md`**
```markdown
# Recherche: <thema>
## Befunde (verdichtet)
- <befund> — Quelle/Verifikation: <…>
## Bewertung (quality-rubric A)
| Dimension | Score | Begründung |
| Genauigkeit | x/10 | … |  (usw.)
## Lücken / Risiken
- <…>
```

---

## Phase 3 — Implementation

**Schritte**
1. Deliverables nach `20_plan.md` erstellen — passende Erstellungs-Skills nutzen (`lernmaterial`, `docx`, `pptx`, `poster-slides-maker` …).
2. **Sofort pausieren** bei jeder Umsetzungs-Entscheidung → AskUserQuestion (mit Empfehlung); in `run-log.md` protokollieren.
3. **Qualitäts-Gate:** alle Resultate gegen `references/quality-rubric.md` (Abschnitt B) bewerten. **Korrektheit empirisch absichern** (Code ausführen, Abfragen/Berechnungen gegen echte Daten testen). Bei hohem Einsatz: unabhängigen **Review-Subagenten** über alle Aufgaben/Lösungen laufen lassen.
4. Bewertete Ergebnisse präsentieren; Deliverables via `present_files` übergeben (falls verfügbar; sonst Dateien verlinken).
5. **Gate:** Übergabe + Hinweis auf Study-Phase.

**Verifikations-Checkliste (Phase 3)**
- [ ] Jede Faktenaussage geprüft (nicht nur plausibel)?
- [ ] Jede Lösung real ausgeführt/getestet, wo möglich?
- [ ] Aufgaben eindeutig (keine interpretationsoffene Erwartung)?
- [ ] Scope getroffen (nicht über-/unterschossen)?
- [ ] Unabhängiger Review-Durchlauf bei hohem Einsatz erfolgt?

---

## Phase 4 — Study

**Schritte (dialogisch, beliebig lang)**
1. Auf Nutzerfragen eingehen: Aufgaben/Lösungen erklären — das *Warum* hinter Mustern.
2. Alternative Lösungswege des Nutzers bewerten; Fehler diagnostizieren; empirisch gegenprüfen.
3. **Feinschliff** gezielt per Edit-Tool: Unschärfen präzisieren, Fehler korrigieren, Material ergänzen — betroffene Stellen, nicht alles neu.
4. Gefundene Material-Schwächen ins Artefakt zurückschreiben (Konsistenz wahren).
5. Endet, wenn der Nutzer fertig ist. Danach anbieten, Wiederholung per Scheduled Task zu automatisieren.
