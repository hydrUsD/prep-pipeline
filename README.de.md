# prep-pipeline

[English](README.md) · **Deutsch**

Ein Claude-Plugin, das dir bei der Vorbereitung hilft: auf eine Klausur, ein Bewerbungsgespräch, eine Zertifizierung, einen Vortrag oder einen technischen Deep-Dive. Es klärt zuerst mit dir, was du brauchst. Dann recherchiert es, erstellt das Material, prüft es und begleitet dich beim Lernen.

## So funktioniert es

| Phase | Was passiert | Du entscheidest |
|---|---|---|
| **1. Besprechung** | Sichtet deine Unterlagen (falls vorhanden) und klärt Ziel, Format, Zeit und Umfang | Ob der Auftrag stimmt |
| **2. Recherche und Planung** | Recherchiert in diesem Rahmen, bewertet die Ergebnisse, entwirft einen Plan | Ob der Plan stimmt |
| **3. Umsetzung** | Erstellt das Lernmaterial und prüft es | Ob das Ergebnis passt |
| **4. Lernen** | Erklärt, beantwortet Fragen, findet deine Fehler und verbessert das Material | Wann du fertig bist |

In jeder Phase gelten drei Regeln:

- **Es fragt, statt zu raten.** Ist eine Entscheidung offen, hält Claude an und fragt nach, mit einer empfohlenen Antwort.
- **Es prüft seine Arbeit.** Rechercheergebnisse und Material werden nach einem [Bewertungsraster](skills/prep-pipeline/references/quality-rubric.md) bewertet. Lösungen werden, wo möglich, wirklich ausgeführt oder nachgerechnet.
- **Es wählt passende Skills.** Claude sichtet zwei Begleit-Plugins, wählt das Passende aus und begründet die Auswahl.

## Installation

### Claude Code

```bash
claude plugin marketplace add hydrUsD/prep-pipeline
```

```bash
claude plugin install prep-pipeline@prep-pipeline
```

Starte danach eine neue Sitzung oder führe in einer offenen `/reload-plugins` aus.

### Claude Cowork

Die Menünamen stammen aus der englischen Anleitung und können in deiner App übersetzt sein.

1. Öffne links in der Seitenleiste **Customize** und dort den Tab **Plugins**.
2. Wähle **Add → Add marketplace → Add from a repository** und gib `hydrUsD/prep-pipeline` ein.
3. Wähle unter **Discover** prep-pipeline aus und klicke auf **Add**.

In einer Team- oder Enterprise-Organisation kann ein Admin einschränken, welche Plugins du hinzufügen darfst.

### Begleit-Plugins (empfohlen)

prep-pipeline ist für die Zusammenarbeit mit zwei Plugins anderer Autoren gebaut. Sie werden nicht automatisch installiert.

| Plugin | Wofür | Lizenz |
|---|---|---|
| [academic-research](https://github.com/JeanDiable/academic-research-plugin) | Recherche, Quellenangaben, Folien, kritische Prüfung | MIT |
| [education-agent-skills](https://github.com/GarethManning/education-agent-skills) | Lernpläne, Übungen, Tutoring, Prüfung von Aufgaben | CC BY-SA 4.0 |

```bash
claude plugin marketplace add JeanDiable/academic-research-plugin
```

```bash
claude plugin install academic-research@academic-research
```

```bash
claude plugin marketplace add GarethManning/education-agent-skills
```

```bash
claude plugin install education-agent-skills@education-agent-skills
```

Nimm das vollständige Paket `education-agent-skills` und nicht eines der kleineren Pakete aus diesem Marketplace, denn prep-pipeline spricht die Skills mit Namen an.

Ohne diese Plugins sagt dir Claude, was fehlt, und arbeitet mit seinen übrigen Werkzeugen weiter. Phasen, Rückfragen und Prüfungen bleiben gleich, es stehen aber weniger spezialisierte Skills bereit.

## Verwendung

Beschreibe, worauf du dich vorbereitest. Hänge Dateien an oder nenne einen Ordner, wenn du Unterlagen hast. Es geht auch ohne.

> Ich habe nächsten Dienstag eine Datenbank-Klausur, hauptsächlich SQL. Meine Unterlagen liegen in diesem Ordner.

> Bereite mich auf ein Bewerbungsgespräch als Junior-Entwickler vor. Ich will souverän über mein eigenes Projekt sprechen.

> Ich brauche bis Freitag einen technischen Deep-Dive zu Vektordatenbanken für einen Pitch.

Du kannst die Pipeline auch direkt starten:

```
/prep-pipeline:prep-pipeline Datenbank-Klausur, Schwerpunkt SQL, noch 6 Stunden
```

Zwei Beispiel-Läufe zeigen den ganzen Ablauf: eine [SQL-Klausur](skills/prep-pipeline/references/example-run.md) und ein [Bewerbungsgespräch über ein eigenes Projekt](skills/prep-pipeline/references/example-run-deep-dive.md). Der zweite umfasst nur die Phasen 1 bis 3.

### Was auf deiner Festplatte landet

Jeder Lauf bekommt einen eigenen Ordner. So kannst du unterbrechen und später weitermachen:

```
_prep/<thema>/
├── run-log.md        Entscheidungen und Fortschritt
├── 00_auftrag.md     der vereinbarte Auftrag
├── 10_recherche.md   Ergebnisse mit Bewertung
├── 20_plan.md        der freigegebene Plan
└── ...               dein Lernmaterial
```

Zum Fortsetzen bittest du Claude, den Lauf in diesem Ordner wieder aufzunehmen. Arbeitest du in einem Git-Repository, trage `_prep/` in deine `.gitignore` ein: Der Ordner kann persönliche Unterlagen enthalten.

## Gut zu wissen

- **Gründlich statt schnell.** Rechne mit mehreren Rückfragen, bevor etwas erstellt wird. Für eine einzelne Erklärung oder ein paar Karteikarten fragst du Claude besser direkt.
- **Es kann viel von deinem Kontingent verbrauchen.** Recherche und Prüfung laufen teils in mehreren Sub-Agenten.
- **Fehler bleiben möglich.** Die Prüfungen verringern sie, schließen sie aber nicht aus. Gleiche Wichtiges mit deinen offiziellen Unterlagen ab.
- **Beachte die Regeln.** Kläre, ob deine Schule, Hochschule oder Prüfungsstelle KI-Hilfe für dein Vorhaben erlaubt.
- **Das Plugin selbst sammelt nichts.** Es besteht aus Anweisungen und einem kleinen Python-Skript, das nur lokale Dateien liest. Claude und die Begleit-Plugins können im Web suchen und verarbeiten deine Unterlagen nach ihren eigenen Bedingungen.

## Aktualisieren und entfernen

```bash
claude plugin marketplace update prep-pipeline
```

```bash
claude plugin update prep-pipeline@prep-pipeline
```

```bash
claude plugin uninstall prep-pipeline
```

## Probleme lösen

| Problem | Lösung |
|---|---|
| Die Pipeline startet nicht von selbst | Starte sie mit `/prep-pipeline:prep-pipeline <thema>` |
| Der Befehl ist unbekannt | Prüfe `claude plugin list` und starte eine neue Sitzung |
| Claude meldet ein fehlendes Begleit-Plugin | Installiere es wie oben beschrieben oder mach ohne weiter |
| Du willst sehen, welche Skills es gibt | `python3 lib/list_catalog.py <plugin-ordner> --grep <begriff>` (Python 3, keine Abhängigkeiten) |

## Aufbau des Repositorys

```
.claude-plugin/          Manifeste für Plugin und Marketplace
lib/list_catalog.py      listet die Skills in einem beliebigen Plugin-Ordner
skills/prep-pipeline/
├── SKILL.md             die vier Phasen und ihre Regeln
└── references/          Playbook, Skill-Auswahl, Bewertungsraster, Beispiele
```

## Mitmachen

Siehe [CONTRIBUTING.md](CONTRIBUTING.md) (englisch, Beiträge gern auch auf Deutsch). Änderungen stehen im [CHANGELOG.md](CHANGELOG.md).

## Lizenz

[MIT](LICENSE). Das Bewertungsraster übernimmt Teile von `academic-research`, siehe [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Dies ist ein unabhängiges Projekt ohne Verbindung zu Anthropic.
