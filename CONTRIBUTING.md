# Contributing

Issues and pull requests are welcome, in English or German.

**Reporting a problem:** say what you asked for, which phase you were in, what happened and what you expected. Include the Claude app and version, and whether the two companion plugins were installed. Remove personal details before pasting anything from `_prep/`.

**Changing the skill:**

1. Fork the repository and create a branch.
2. Try your change in a real session: `claude --plugin-dir .`
3. Check the manifests: `claude plugin validate . --strict`
4. Add a line to `CHANGELOG.md` and open a pull request.

The skill text is German; please keep it that way within existing files. `SKILL.md` wins if it conflicts with a reference file, so change it first. Update both READMEs when behaviour or installation changes.

Contributions are released under the [MIT License](LICENSE).
