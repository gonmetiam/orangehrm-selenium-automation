# Test execution summary

**Gon Metiam · OrangeHRM — UI Test Automation**

The final regression completed **25 of 25 cases in 7m 21s**, with zero failures, skips or errors. The initial module runs had two timeouts.

| Run | Cases | Passed | Failed | Duration |
| --- | ---: | ---: | ---: | ---: |
| Environment smoke, separate | 1 | 1 | 0 | 16.07s |
| Authentication | 6 | 6 | 0 | 87.95s |
| PIM | 8 | 8 | 0 | 213.89s |
| Initial navigation and session | 11 | 9 | 2 | 278.50s |
| Targeted retest | 2 | 2 | 0 | 24.73s |
| Full regression | 25 | 25 | 0 | 7m 21s |

- **Initial pass rate of 92%** comes from (6 + 8 + 9) / 25 across the three module runs.
- **Final pass rate of 100%** comes from 25 / 25 in a single regression run.
- The smoke test and targeted repeats are excluded from both denominators.

## Evidence and interpretation

The [case-level results](../evidence/results.md) use the local authentication, PIM, initial navigation/session, navigation retest and regression HTML reports. The smoke result and wall times come from the author's execution record. Case durations in the HTML are rounded.

TC-016 and TC-020 each raised Selenium `TimeoutException`. Neither recurred during the [retest](retest-report.md) or final regression. The [observations](findings-and-observations.md) explain the evidence and its limits. No root cause was established.

The recorded environment used Windows, Python 3.14.6, Selenium 4.55.0, Pytest 9.2.0 and pytest-html 4.2.0. The official suite ran sequentially in headless Chrome against the public demo.
