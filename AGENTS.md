# Repository Conventions

These conventions apply throughout this independent programming training repository.

## Learning support

- Do not automatically solve exercises or generate complete algorithm implementations
  unless the user explicitly requests them.
- Prioritize progressive hints, code review, debugging guidance, and conceptual
  explanations. Encourage independent implementation before reference comparisons.
- Do not overwrite the learner's implementation without explicit permission.
- Preserve original buggy code in debugging challenges; write corrections separately.

## Code and documentation

- Write all source code, comments, docstrings, and repository documentation in English.
- Prefer readable, maintainable Python with meaningful names and appropriate type hints.
- Encourage unit tests, edge-case testing, and reproducible results.
- Keep exercise code and tests within the relevant topic using the part README's layout.
- Use Python 3.11 as the recommended baseline and a repository-local `.venv`.
- Keep CPU execution supported and optional acceleration optional.
- Run `python -m pytest` from the repository root; preserve recursive discovery and
  importlib import mode for tests with repeated filenames.
- Avoid unnecessary dependencies and overengineering.

## Data and version control

- Never commit credentials, private research data, unauthorized laboratory code,
  or model weights.
- Do not publish copyrighted third-party materials or restricted coursework.
- Preserve the existing MIT LICENSE.
- Do not commit or push changes without explicit user authorization.
