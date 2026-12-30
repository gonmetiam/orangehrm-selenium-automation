# Findings and observations

The initial navigation/session run had two intermittent Selenium timeouts. Both passed on targeted retest and in the final regression. **Root cause remains unconfirmed for each observation.**

## TC-016 · Leave heading did not appear

From the Dashboard, select Leave. The test expects a Leave URL and the Leave heading. The trace reached the explicit wait for the heading and raised `TimeoutException`. The [original screenshot](../evidence/tc-016-http-500.png) shows Chrome displaying HTTP ERROR 500 for the demo host. That page prevented verification of the expected heading during this attempt. The capture does not explain why the service returned the error.

## TC-020 · Return from Directory timed out

Open Directory, verify its heading and select Dashboard. The test expects the Dashboard heading and index URL. The trace shows a renderer response timeout of 45 seconds during the Dashboard click. The screenshot still showed Directory at capture time. It remains private because it contains profile and employee information. The available evidence cannot distinguish a browser delay from an application or network delay.

## Follow-up

If either symptom recurs, record the time, route, browser version and failing wait or command. Compare the response status with the browser state, retaining only sanitized diagnostics. Review reproducibility before assigning a cause or recommending a change. The [retest](retest-report.md) establishes the later outcomes only.
