# UI test plan

**Gon Metiam · OrangeHRM — UI Test Automation**

## Objective and scope

Verify that a demo user can sign in, navigate the application, manage synthetic employee records and return to a logged-out state. The target is the [public OrangeHRM demo](https://opensource-demo.orangehrmlive.com/). Run sequentially on Windows with headless Chrome. The [case catalogue](test-cases.md) and [CSV](test-cases.csv) specify steps, expected outcomes and automation IDs.

| Range | Count | Risk addressed |
| --- | ---: | --- |
| TC-001–006 | 6 | Incorrect login acceptance, missing validation or failed logout |
| TC-007–014 | 8 | Missing name validation, incorrect employee details or search results |
| TC-015–021 | 7 | Broken module links, Dashboard return or menu filtering |
| TC-022–025 | 4 | Visible password entry, failed reset cancellation or unauthenticated Dashboard access |

## Execution and data controls

1. Install the pinned dependencies using the [setup instructions](../README.md). Confirm Chrome can reach the demo. Run the optional root smoke test separately.
2. Verify 25 collected tests. Use a fresh browser per case and the published demo account only. Run sequentially to limit traffic.
3. TC-012 and TC-013 each create one synthetic employee using a UUID-derived ID and names. Delete only a unique exact match and verify the empty search result. Stop and review any cleanup error before another write. A failed redirect or interrupted session can leave a record behind.
4. Keep the remaining tests read-only. Never submit a reset request, change an account or edit another user's employee.
5. Save separate reports for the initial runs, targeted retest and full regression. Review failed steps and screenshots locally. Publish only reviewed evidence.

## Evaluation

Count each official case once per full run. Report failures, setup or teardown errors and skips separately. A demo permission restriction can produce a blocked skip. A clean regression requires all 25 to pass with zero errors or skips. Preserve the original outcomes when a retest passes. Investigate repeated timeouts with the exact step, URL, browser state and timing.

## Limits

Coverage is restricted to the selected Chrome UI workflows and public demo role. The suite omits cross-browser, mobile, performance, accessibility, API and comprehensive authorization testing. It checks the password input type and reset navigation only. Shared records, service availability and UI changes can affect reproducibility.
