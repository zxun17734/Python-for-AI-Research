# Part C: Debugging and Practical Coding

## Overview

Use this part to practice systematic debugging, code comprehension, testing, and
practical research engineering. The daily practice block is 15 minutes. The
initial structure contains no debugging challenges or solutions.

## Learning objectives

- Reproduce failures and reduce them to small, informative cases.
- Trace program state, array shapes, device placement, and data flow.
- Form testable hypotheses and identify root causes from evidence.
- Add regression tests and improve code without changing intended behavior.

## Topic index

1. [Python Debugging](01_python_debugging/)
2. [NumPy and PyTorch Debugging](02_numpy_and_pytorch_debugging/)
3. [ML and DL Debugging](03_ml_dl_debugging/)
4. [LLM and VLM Debugging](04_llm_vlm_debugging/)
5. [Data Processing](05_data_processing/)
6. [Code Reading and Refactoring](06_code_reading_and_refactoring/)
7. [Testing and Validation](07_testing_and_validation/)
8. [Performance Optimization](08_performance_optimization/)
9. [Research Utilities](09_research_utilities/)
10. [Practical Coding Interviews](10_practical_coding_interviews/)

## Expected skills and competencies

Develop confidence reading unfamiliar code, interpreting tracebacks, inspecting
intermediate values, and separating symptoms from causes. Practice safe
refactoring, input validation, reproducible data handling, and measurement before
performance optimization.

## Exercise organization conventions

For a future challenge, use this layout within the relevant topic:

```text
challenge_name/
├── README.md
├── buggy.py
├── fixed.py
└── test_fix.py
```

This is a documentation example; no challenge files are created initially.
Preserve `buggy.py` unchanged as the original case and write the correction in
`fixed.py`. The README should record expected and actual behavior, reproduction
steps, hypotheses, root cause, and lessons. Tests should demonstrate the failure
and verify the correction. Use English throughout and keep challenge imports
explicit when directories are not Python packages.

Use synthetic or authorized public inputs. Do not include credentials, private
research data, restricted laboratory code, or large generated artifacts.

## Recommended learning workflow

1. Read the code and state its intended behavior before making changes.
2. Reproduce the failure with the smallest useful input.
3. Inspect evidence and test one hypothesis at a time; request diagnostic hints
   if needed instead of an immediate fix.
4. Preserve the original code and implement a focused correction independently.
5. Add a regression test plus relevant edge cases; run the full suite.
6. Review the explanation, readability, and any performance implications.
7. Record the failure pattern and revisit it through spaced repetition.

Run `python -m pytest` from the repository root using the local virtual environment.
See the [root guide](../README.md) for setup and shared conventions.
