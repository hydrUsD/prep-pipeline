# prep-pipeline

**English** · [Deutsch](README.de.md)

A Claude plugin that helps you prepare for something: an exam, a job interview, a certification, a talk or a technical deep dive. It first agrees with you on what you need, then researches, builds the material, checks it, and stays with you while you study.

> The skill's instructions are written in German. Claude is told to talk to you in your own language, so you can use it in English.

## How it works

| Phase | What happens | You decide |
|---|---|---|
| **1. Discussion** | Looks through your material (if any) and settles goal, format, time and scope | Whether the brief is right |
| **2. Research & planning** | Researches within that scope, rates the findings, drafts a plan | Whether the plan is right |
| **3. Implementation** | Creates the study material and checks it | Whether the result fits |
| **4. Study** | Explains, answers questions, finds your mistakes and improves the material | When you are done |

Three rules apply in every phase:

- **It asks instead of guessing.** When a decision is open, Claude pauses and asks, with a recommended answer.
- **It checks its work.** Findings and material are rated against a [rubric](skills/prep-pipeline/references/quality-rubric.md). Where possible, solutions are actually run or calculated.
- **It picks suitable skills.** Claude looks through two companion plugins, chooses what fits and tells you why.

## Installation

### Claude Code

```bash
claude plugin marketplace add hydrUsD/prep-pipeline
```

```bash
claude plugin install prep-pipeline@prep-pipeline
```

Start a new session afterwards, or run `/reload-plugins` in an open one.

### Claude Cowork

1. Open **Customize** in the left sidebar and go to the **Plugins** tab.
2. Choose **Add → Add marketplace → Add from a repository** and enter `hydrUsD/prep-pipeline`.
3. Under **Discover**, select prep-pipeline and choose **Add**.

In a Team or Enterprise organization, an admin may restrict which plugins you can add.

### Companion plugins (recommended)

prep-pipeline is built to work with two plugins by other authors. They are not installed automatically.

| Plugin | Used for | License |
|---|---|---|
| [academic-research](https://github.com/JeanDiable/academic-research-plugin) | Research, citations, slides, critical review | MIT |
| [education-agent-skills](https://github.com/GarethManning/education-agent-skills) | Study plans, exercises, tutoring, assessment checks | CC BY-SA 4.0 |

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

Install the full `education-agent-skills` bundle rather than one of the smaller packs in that marketplace, because prep-pipeline refers to its skills by name.

Without these plugins, Claude tells you what is missing and continues with its other tools. The phases, questions and checks stay the same, but there are fewer specialised skills to draw on.

## Usage

Describe what you are preparing for. Attach files or name a folder if you have material; it also works without any.

> I have a database exam next Tuesday, mostly SQL. My notes are in this folder.

> Prepare me for an interview as a junior developer. I want to talk confidently about my own project.

> I need a technical deep dive on vector databases for a pitch on Friday.

You can also start it directly:

```
/prep-pipeline:prep-pipeline database exam, focus on SQL, 6 hours left
```

Two example runs (in German) show the whole process: an [SQL exam](skills/prep-pipeline/references/example-run.md) and an [interview about your own project](skills/prep-pipeline/references/example-run-deep-dive.md). The second one covers phases 1 to 3 only.

### What ends up on your disk

Each run gets its own folder, so you can stop and continue later:

```
_prep/<topic>/
├── run-log.md        decisions and progress
├── 00_auftrag.md     the agreed brief
├── 10_recherche.md   findings and their ratings
├── 20_plan.md        the approved plan
└── ...               your study material
```

To continue, ask Claude to pick up the run in that folder. If you work inside a Git repository, add `_prep/` to your `.gitignore`: the folder can contain personal material.

## Good to know

- **It is thorough, not quick.** Expect several questions before anything is created. For a single explanation or a handful of flashcards, just ask Claude directly.
- **It can use a lot of your quota.** Research and reviews may run in several sub-agents.
- **It can still be wrong.** The checks reduce mistakes but do not rule them out. Verify anything important against your official material.
- **Check the rules.** Make sure your school, university or examiner allows AI help for what you are doing.
- **The plugin itself collects nothing.** It consists of instructions and one small Python script that only reads local files. Claude and the companion plugins may search the web and process your material under their own terms.

## Update and uninstall

```bash
claude plugin marketplace update prep-pipeline
```

```bash
claude plugin update prep-pipeline@prep-pipeline
```

```bash
claude plugin uninstall prep-pipeline
```

## Troubleshooting

| Problem | What to do |
|---|---|
| The pipeline does not start by itself | Start it with `/prep-pipeline:prep-pipeline <topic>` |
| The command is unknown | Check `claude plugin list`, then start a new session |
| Claude says a companion plugin is missing | Install it as shown above, or just continue without it |
| You want to see which skills are available | Run `python3 lib/list_catalog.py <plugin folder> --grep <term>` (Python 3, no dependencies; output headings are German) |

## Repository layout

```
.claude-plugin/          plugin and marketplace manifests
lib/list_catalog.py      lists the skills found in any plugin folder
skills/prep-pipeline/
├── SKILL.md             the four phases and their rules
└── references/          playbook, skill selection, rubric, example runs
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE). The quality rubric adapts parts of `academic-research`, see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). This is an independent project and is not affiliated with Anthropic.
