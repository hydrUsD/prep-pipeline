# Qualitäts-Rubric

Bewertungsstandard für das Qualitäts-Gate (Grundprinzip 3). Nachempfunden dem `evaluation-rubric` aus `academic-research` (1–10-Anker, Schwellenwert, Überarbeitungs-Priorität, Flag für strukturelle Grenzen) und den Validitäts-Checks aus `education-agent-skills`. Es gibt zwei Bewertungsziele: **A) Recherche-Ergebnisse** (Phase 2) und **B) Deliverables** (Phase 3).

## Geliehene Standards (vor dem Bewerten heranziehen)

- **Empirische Verifikation ist Pflicht, wo möglich:** Fakten prüfen, Code ausführen, Abfragen gegen echte Daten testen, rechnen. Eine Behauptung gilt erst als „korrekt", wenn sie geprüft wurde — nicht, wenn sie plausibel klingt.
- **Validitäts-Skills zweckentfremden:** `assessment-validity-checker`, `feedback-quality-analyser`, `cross-cultural-task-validity-checker`, `criterion-referenced-rubric-generator` (aus `education-agent-skills`) sowie `paper-reviewing`/`paper-polishing` (aus `academic-research`) als unabhängige Prüfinstanz nutzen. Bei hohem Einsatz: Prüfung durch einen separaten Review-Subagenten.
- **Quellenkritik:** `source-credibility-evaluation-protocol`, `ai-hallucination-fact-check-protocol` für Rechercheergebnisse.

## Unabhängige Sub-Agenten-Bewertung (erstklassiger Schritt)

Bei nicht-trivialen oder hochkritischen Ergebnissen ist die Bewertung **nicht** allein durch den Hauptlauf zu erledigen, sondern durch einen **separaten Review-Subagenten** (Agent-Tool) — analog zu den parallelen Bewertungs-Agenten in `academic-research`. So funktioniert es:

1. Den Subagenten mit den zu prüfenden Artefakten **und** dieser Rubric beauftragen; klar instruieren: nur Probleme melden + konkreter Fix, keine Lob-Floskeln, **keine** eigenen Änderungen.
2. Wo möglich, dem Subagenten Referenzdaten/Schema mitgeben, damit er **empirisch** prüfen kann (Code/Abfragen ausführen).
3. Befunde des Subagenten kritisch gegenlesen (auch der Prüfer kann irren), berechtigte Punkte beheben, unberechtigte begründet verwerfen.
4. Das Ergebnis der Prüfung dem Nutzer transparent zusammenfassen.

Für Recherche (A) und Deliverables (B) gleichermaßen anwendbar.

---

## A) Recherche-Ergebnisse

| Dimension | 1–3 | 4–6 | 7–8 | 9–10 |
|---|---|---|---|---|
| **Genauigkeit / Faktentreue** *(hartes Gate)* | Fehler/unbelegte Behauptungen | überwiegend richtig, ungeprüft | geprüft, belastbar | vollständig verifiziert, Quellen genannt |
| **Quellenqualität** | keine/zweifelhafte Quellen | gemischt | solide, nachvollziehbar | primär/maßgeblich, aktuell |
| **Scope-Treue** | am Auftrag vorbei | teils abweichend | im Rahmen | exakt im vereinbarten Scope + Gewichtung |
| **Relevanz / Gewichtung** | trifft das Ziel nicht | grob | zielgerichtet | priorisiert nach Wirkung aufs Ziel |
| **Vollständigkeit** | große Lücken | erkennbare Lücken | keine kritischen Lücken | abschließend, Lücken benannt |

---

## B) Deliverables (erstelltes Material)

| Dimension | 1–3 | 4–6 | 7–8 | 9–10 |
|---|---|---|---|---|
| **Korrektheit** *(hartes Gate)* | enthält Fehler | ungeprüft | geprüft | empirisch verifiziert (ausgeführt/getestet) |
| **Didaktische Eignung** | passiv/ineffektiv | okay | evidenzbasiert (Abruf, verteiltes Üben …) | optimal auf Lernziel & -typ zugeschnitten |
| **Ziel-/Format-Treue** | falsches Format | grob passend | nah am Zielformat | klausur-/interview-/pitch-getreu |
| **Scope-Treue** | deckt Scope nicht | über-/unterschießt | deckt Scope | genau der vereinbarte Umfang |
| **Klarheit / Eindeutigkeit** | interpretationsoffen | teils unscharf | eindeutig | keine Interpretationslücke; Spalten/Erwartung benannt |
| **Aktivierung** | nur zum Lesen | wenig aktiv | fördert aktives Üben | erzwingt aktiven Abruf/Anwendung |

> **Klarheit-Hinweis:** Wenn die „richtige" Lösung von einer Annahme abhängt, die die Aufgabe nicht hergibt, ist die **Aufgabe** zu präzisieren (Spalten/Erwartung nennen oder Beispielausgabe ergänzen) — nicht die Lösung zu verteidigen.

---

## Bewertungs-Regeln

- **Format:** je Dimension Score + 1–2 Sätze Begründung; Gesamt = Mittelwert; schwächste Dimensionen + konkrete Überarbeitungs-Aktion ausweisen.
- **Schwellenwert:** alle Dimensionen ≥ 7/10.
- **Hartes Gate:** *Genauigkeit* (A) bzw. *Korrektheit* (B) müssen effektiv verifiziert sein. Ein nachgewiesener Fehler ist disqualifizierend — überarbeiten, bis behoben, niemals „läuft schon" durchwinken.
- **Überarbeitungs-Priorität:** (1) größter Abstand zum Schwellenwert zuerst; (2) inhaltliche Dimensionen (Korrektheit, didaktische Eignung) vor Präsentation (Klarheit, Format) bei gleichem Abstand.
- **Strukturelle Grenze:** Erreicht eine Dimension nach 2 gezielten Runden den Schwellenwert nicht, transparent kennzeichnen:
  ```
  ⚠️ Strukturelle Grenze: [Dimension] bei [X]/10
  Grund: [warum ohne grundlegende Änderung nicht verbesserbar]
  Empfehlung: [akzeptieren / Scope reduzieren / anders aufziehen]
  ```
- **Präsentation:** bewertete Ergebnisse dem Nutzer zeigen — Stärken knapp, gefundene Probleme mit konkretem Fix. Keine Lob-Floskeln, nur Substanz.
