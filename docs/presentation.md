# Better Testing with `expecttest`
*For Large Codebases & Complex Logic*

## The Problem with Large Codebases

In large systems (like PyTorch, compilers, or complex state machines), tests often involve:
1.  **Complex Outputs:** Long strings, IR dumps, AST trees, or large JSON blobs.
2.  **High Friction:** Writing the "expected" string manually is tedious and error-prone.
3.  **Drift:** When a log format or string representation changes slightly, updating 500 tests manually is a nightmare.

## The Solution: Expect Tests (Snapshot Testing)

`expecttest` (used heavily in PyTorch) brings **inline snapshot testing** to Python.

### Key Concepts

1.  **Inline Expectations:** The expected output lives *right next* to the assertion in your code, not in a separate json file. This keeps tests readable.
    ```python
    self.assertExpectedInline(get_ir(node), """
    graph(%x : Float(10, 20)):
      %1 : Float(10, 20) = aten::mul(%x, %x)
      return (%1)
    """)
    ```

2.  **Auto-Updating (The "Magic"):**
    Instead of manually editing the string, you run:
    ```bash
    EXPECTTEST_ACCEPT=1 pytest
    ```
    The library automatically updates the python file with the new actual output.

### Workflow for Reading Groups / Developers

1.  **Develop:** Write code, leave expectations empty.
2.  **Generate:** Run with `ACCEPT=1` to populate the tests.
3.  **Review:** Use `git diff` to verify the generated expectations are correct. ** The Diff becomes the Review.**
4.  **Refactor:** Change internal logic. If output changes, run `ACCEPT=1` again. If the diff looks good, you're done.

## Applicability

*   **Compilers/Parsers:** verifying ASTs or IRs.
*   **State Machines:** verifying the state at each step (see `demo/advanced_math.py`).
*   **Legacy Code:** Quickly "locking in" behavior of legacy systems before refactoring ("Golden Master" testing).
