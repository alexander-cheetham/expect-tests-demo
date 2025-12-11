# Using expecttest with pytest

`expecttest` is framework-agnostic but pairs powerfully with `pytest`.

## Basic Usage

You can use the standalone `assert_expected_inline` function in your pytest functions:

```python
from expecttest import assert_expected_inline

def test_example():
    assert_expected_inline("actual", """expected""")
```

## The "Golden Master" Workflow

The core power of `expecttest` comes from its auto-updating capability.

1.  **Write invalid expectations:** Start with an empty string or placeholder.
    ```python
    assert_expected_inline(complex_output, """""")
    ```

2.  **Run with ACCEPT=1:** Run your tests with the environment variable `EXPECTTEST_ACCEPT=1`.
    ```bash
    EXPECTTEST_ACCEPT=1 uv run pytest
    ```
    This will **modify your source code** to match the actual output.

3.  **Review the Diff:** Check your git diff. This is your chance to verify that the "actual" output is indeed correct.

4.  **Commit:** Once verified, commit the changes. Your test is now "locked" to this behavior.

## Why is this better?

*   **Speed:** No need to copy-paste complex strings into your test file.
*   **Accuracy:** Eliminates human error in constructing expected strings.
*   **Maintenance:** When requirements change, simply re-run with `ACCEPT=1` and review the diff to update your tests.

## Handling `.bak` files

When you run with `EXPECTTEST_ACCEPT=1`, the tool modifies your source files in place. To prevent data loss in case of a bug or bad update, it creates a backup of the original file.

*   **Creation:** A `filename.py.bak` file is created the **first time** a file is modified during a test session. It contains the source code *before* any changes were applied.
*   **Management:**
    1.  **Ignore them:** Add `*.bak` to your `.gitignore` to keep your repo clean.
    2.  **Delete them:** Once you have verified the changes (via `git diff`) and committed them, you can safely delete the `.bak` files.
    3.  **Restore:** If `expecttest` garbles your file, rename the `.bak` file back to `.py` to revert the changes.

## Resetting Expectations (For Demos)

If you want to "reset" the tests to show the auto-update feature from scratch:

1.  **Git Revert (Recommended):** If you committed the initial "blank" state, simply run:
    ```bash
    git checkout demo/
    ```
2.  **Manually:** You can manually replace the filled strings with empty strings `""""""`.
3.  **Note:** You **do not** need to blank out expectations to update them. `EXPECTTEST_ACCEPT=1` will overwrite *existing* populated strings if the output has changed.
