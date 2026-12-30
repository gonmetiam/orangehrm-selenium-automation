# Targeted navigation retest

**Scope** — Repeat the two failed checks from the initial 11-case navigation/session run on the public demo, using a fresh signed-in session per case.

| Case | Initial observation | Targeted retest | Full regression |
| --- | --- | --- | --- |
| TC-016 | Timed out waiting for Leave heading | Passed | Passed |
| TC-020 | Renderer timeout returning from Directory | Passed | Passed |

Both selected checks passed in **24.73 seconds total**. Leave displayed its heading and module URL. The second case opened Directory and returned to the Dashboard heading and index URL. Neither timeout reproduced. The root causes remain unconfirmed.

## Repeat in Windows Command Prompt

From the project root with the virtual environment active, run

```cmd
python -m pytest tests\test_navigation.py -k "TC-016 or tc_020" -v --html=reports\latest-retest.html
```

Expect two selected and five deselected navigation cases. Keep the initial report separate. See the [execution summary](test-execution-summary.md) and [evidence](../evidence/results.md).
