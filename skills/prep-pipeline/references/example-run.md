# Beispiel-Lauf: SQL-Datenbank-Klausur

Ein vollständiger, realer Lauf der Pipeline über alle vier Phasen. Zeigt, wie Routing, Gates und Qualitäts-Verifikation zusammenspielen. (Domäne: Berufsschul-Klausur; dieselbe Mechanik gilt für Bewerbung, Deep-Dive usw.)

## Ausgangslage
Nutzer übergibt einen Ordner mit Kursmaterial (Theorie-PDFs, SQL-Übungen, DB-Dump, frühere Klausur) und sagt: „Dienstag ist Datenbank-Klausur, Schwerpunkt SQL. Lass uns erst besprechen, wie wir am effizientesten lernen." Zeit: heute ~1,5 h, morgen ~6 h.

## Phase 1 — Discussion / Pre-Planning
- **Material gesichtet:** Vorbereitungs-Aufgaben + Musterlösung (100 % SQL), ZPA-Syntaxblatt, 48 Übungsaufgaben + DB-Dump, letzte Klausur (reine Theorie).
- **Relevanz-Analyse:** Abgleich „letzte Klausur (ERD/Normalisierung) vs. Umsetzungs-Material" → Schluss: SQL dominiert, DDL/DML als Brücke wahrscheinlich, ERD-Zeichnen unwahrscheinlich.
- **Routing:** `spaced-practice-scheduler` (Plan), `practice-problem-sequence-designer` (Aufgaben-Staffelung), `lernmaterial` (Karten/Probeklausur); zur Verifikation Bash+SQLite; zur Schluss-Prüfung `academic-research`-Reviewstandards (zweckentfremdet, da kein perfekter SQL-Prüf-Skill existiert — transparent gemacht).
- **Gate (AskUserQuestion):** Übungsformat? → „Live-DB (Empfohlen)". Material? → Lernplan + Übungsset + Karten/Probeklausur. Theorie-Risiko? → „primär SQL".

## Phase 2 — Research & Planning
- **Recherche im Scope:** alle Aufgabentypen des Vorbereitungsblatts extrahiert und gewichtet (JOINs + Aggregation = Kern; Subqueries; DDL/DML).
- **Entscheidungs-Gate:** Vergleich `Umsetzen von Geschäftsmodellen` ↔ letzte Klausur ergab eine offene Frage → pausiert, Nutzer bestätigte die Heuristik „was letztes Mal fehlte, kommt jetzt".
- **Qualitäts-Gate (A):** Müsli-Dump nach SQLite konvertiert und geladen → Befunde gegen echte Daten abgesichert (nicht nur plausibel).
- **Plan gemeinsam festgezurrt:** 33 kuratierte Aufgaben, gestaffelt nach Mustern, eingepasst in das Zeitbudget; Blöcke für heute/morgen.

## Phase 3 — Implementation
- **Erstellt:** Lernplan, Übungsset (33 Aufgaben + Lösungen), Live-DB-Paket (Docker + Adminer + Reset), Karteikarten (40), Probeklausur (FlinkRad, 100 P).
- **Korrektheit empirisch abgesichert:** jede Übungslösung gegen die Müsli-DB ausgeführt; jede Probeklausur-Lösung gegen ein eigens angelegtes FlinkRad-Schema getestet.
- **Sub-Agenten-Review:** unabhängiger Prüf-Durchlauf über alle Aufgaben/Lösungen → fand zwei Formulierungs-Schwächen, die nachgeschärft wurden.
- **Gate:** Deliverables übergeben, Hinweis auf Study-Phase.

## Phase 4 — Study
- Während des Lernens: INNER- vs. LEFT-JOIN erklärt, `COUNT(*)` vs. `COUNT(Spalte)`, `WHERE` vs. `HAVING`.
- **Echte Fehlerdiagnose:** Eine Nutzerlösung mit JOIN+`SUM` wirkte „gleich", war aber durch **fan-out** verfälscht — per DB-Lauf nachgewiesen (−40 statt 10) und erklärt.
- **Feinschliff:** Eine interpretationsoffene Aufgabe (Spaltenauswahl nicht vorgegeben) wurde per Edit präzisiert + Hinweis ergänzt.

## Lehren für die Pipeline
1. **Empirische Verifikation schlägt Plausibilität** — der fan-out-Fehler wäre durch bloßes Drüberlesen nicht aufgefallen.
2. **Gates verhindern Fehlannahmen** — die Format-/Scope-Fragen vorab haben den ganzen Plan richtig ausgerichtet.
3. **Zweckentfremden offen kennzeichnen** — kein perfekter SQL-Prüf-Skill existierte; das wurde transparent gemacht statt kaschiert.
