# Part B: AI Algorithm Implementations

## Overview

Use this part to translate mathematical foundations and research ideas into
independent implementations. It spans numerical programming, classical machine
learning, deep learning, and modern AI research. The daily practice block is
25 minutes. No algorithms have been implemented in this initial structure.

## Learning objectives

- Derive algorithms from objectives, assumptions, and mathematical definitions.
- Reason about tensor shapes, gradients, numerical stability, and computational cost.
- Implement and validate small components before building larger systems.
- Develop reproducible experiments and critically compare results with expectations.

## Topic index

1. [NumPy Fundamentals](01_numpy_fundamentals/)
2. [PyTorch Fundamentals](02_pytorch_fundamentals/)
3. [Machine Learning](03_machine_learning/)
4. [Optimization](04_optimization/)
5. [Deep Learning](05_deep_learning/)
6. [Computer Vision](06_computer_vision/)
7. [Reinforcement Learning](07_reinforcement_learning/)
8. [Attention and Transformers](08_attention_and_transformers/)
9. [Large Language Models](09_large_language_models/)
10. [Multimodal Learning](10_multimodal_learning/)
11. [Generative Models](11_generative_models/)
12. [Paper Implementations](12_paper_implementations/)

## Expected skills and competencies

Build competence in numerical reasoning, automatic differentiation, model
components, optimization behavior, and paper reading. Be able to distinguish
an implementation error from an experimental assumption and explain a result's
limitations. Prioritize small CPU experiments before scaling.

## Exercise organization conventions

For a future implementation, use this layout within the relevant topic:

```text
algorithm_name/
├── README.md
├── implementation.py
├── test_implementation.py
└── demo.ipynb
```

This is a documentation example; no implementation files are created initially.
`demo.ipynb` is optional. Keep the implementation and tests usable without a
notebook. The README should document the formulation, assumptions, tensor shapes,
references, validation plan, reproducibility details, and limitations. Cite papers
with links rather than copying restricted materials. Use English throughout.

Keep implementations self-contained and use explicit local file loading in tests
when needed. Add dependencies only when a specific task requires them. CPU must
remain supported; any later MPS path should be optional and checked at runtime.

## Recommended learning workflow

1. Read the mathematical formulation and derive the essential operations.
2. Specify shapes, dtypes, objective functions, and expected behavior on tiny inputs.
3. Implement independently, starting with the smallest verifiable component.
4. Test shapes, numerical properties, edge cases, and gradients where relevant.
5. Run a small reproducible CPU experiment; record versions, seeds, and observations.
6. Request conceptual hints or code review before seeking a complete reference.
7. Revisit the derivation and implementation through spaced repetition and
   document remaining discrepancies or research questions.

Run `python -m pytest` from the repository root using the local virtual environment.
See the [root guide](../README.md) for setup and testing conventions.
