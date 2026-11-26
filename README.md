# Python for AI Research

A personal repository for sustained Python programming practice and research
engineering. It supports preparation for AI, ML, deep learning, and LLM research,
doctoral study, and technical interviews through independent implementation,
testing, and reflection.

The repository currently provides the learning structure and environment smoke
tests. Topic directories are placeholders; no exercise solutions or algorithm
implementations are included.

## Learning objectives

- Build fluency in Python, data structures, and algorithmic reasoning.
- Translate mathematical definitions and research papers into working code.
- Develop reliable debugging, testing, and code comprehension skills.
- Practice reproducible experiments and maintainable research software.
- Explain design decisions, correctness, and computational complexity.

## Repository structure

The learning route contains **35 topics** across the three parts.

| Part | Topics | Focus | Daily practice |
| --- | --- | --- | --- |
| [Part A: Data Structures and Algorithms](Part-A-Data-Structures-and-Algorithms/) | 13 | Python proficiency, problem solving, and technical interviews | 20 minutes |
| [Part B: AI Algorithm Implementations](Part-B-AI-Algorithm-Implementations/) | 12 | Mathematical foundations and independent AI implementations | 25 minutes |
| [Part C: Debugging and Practical Coding](Part-C-Debugging-and-Practical-Coding/) | 10 | Debugging, testing, code reading, and research engineering | 15 minutes |

Each part's README indexes its topic directories. Shared environment smoke tests
live in [tests/](tests/). Permanent assistant conventions are in [AGENTS.md](AGENTS.md).

## Daily training schedule

Use a 60-minute session: 20 minutes for Part A, 25 minutes for Part B, and
15 minutes for Part C. Resume unfinished work in the next session rather than
requiring a complete solution every day. End each block by recording the current
approach, a difficulty, or the next step in the relevant exercise README.

## Learning methodology

1. Attempt the task independently and write down assumptions before seeking help.
2. For AI algorithms, derive the mathematical formulation, tensor shapes,
   objectives, and gradients before implementing them.
3. Request progressive hints and conceptual explanations when blocked. Compare
   against reference solutions only after an independent implementation attempt.
4. Review correctness, readability, and time and space complexity. For numerical
   code, also consider stability, precision, and memory use.
5. Test small cases, edge cases, and failure modes; debug from reproducible evidence.
6. Record lessons and revisit tasks using spaced repetition, for example after
   one day, one week, and one month. Refine the approach as understanding improves.

AI assistance should support reasoning, code review, and debugging. Complete
solutions should only be generated when explicitly requested.

## Environment setup

Python **3.11** is recommended; the smoke tests require Python **3.11 or newer**.
Use an existing compatible interpreter. Keep all dependencies in a repository-local
`.venv`; do not install them into the global Python environment.

Clone the repository and enter it if needed:

```bash
git clone https://github.com/zxun17734/Python-for-AI-Research.git
cd Python-for-AI-Research
```

On macOS or Linux:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

On Windows (PowerShell):

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell activation is restricted, use `.\.venv\Scripts\python.exe` in
place of `python` in the following commands; activation is optional.

Install the initial dependencies: NumPy, PyTorch, and pytest.

```bash
python -m pip install -r requirements.txt
python -m pytest
```

For a CPU-only installation on Linux or Windows, install the CPU PyTorch wheel
first, then run the dependency installation above:

```bash
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
```

CPU execution is the default convention. CUDA and external GPUs are not required.
Future PyTorch exercises may offer optional Apple Silicon MPS acceleration after
checking `torch.backends.mps.is_available()`, while retaining a CPU path. The
environment smoke tests always use CPU tensors.

Dependencies are intentionally minimal and unpinned at this stage. Record the
Python version, package versions, and random seeds with future experiments; add
version constraints when an exercise requires them. Introduce additional packages
only when needed. The optional notebook convention does not require Jupyter now.
Leave the environment with `deactivate` when finished.

## Testing

From the repository root, with `.venv` active:

```bash
python -m pytest
```

[pytest.ini](pytest.ini) discovers `test_*.py` files recursively throughout the
repository, including all three training parts. Importlib import mode allows
different exercise directories to use the same test filename without module-name
collisions. The initial suite checks the Python version, a NumPy array operation,
and a PyTorch CPU tensor operation without network access or external data.

## Code organization conventions

- Place each future task in its topic directory using a descriptive `snake_case`
  folder name. Each part's README defines its exercise layout.
- Write source code, comments, docstrings, and documentation in English.
- Prefer readable Python, meaningful names, and appropriate type hints.
- Keep tests next to their exercises; reserve `tests/` for shared checks.
- Explain assumptions, mathematical foundations, complexity, and lessons in the
  exercise README. Document seeds and tolerances for numerical tests.
- Preserve original buggy code and add fixes separately in debugging challenges.
- Keep credentials, private research data, restricted materials, model weights,
  and generated experiment outputs outside version control.

## License

This project is licensed under the [MIT License](LICENSE).
