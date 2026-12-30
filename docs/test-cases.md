# Test cases

Gon Metiam · OrangeHRM — UI Test Automation

Each test starts in a fresh browser. The [CSV](test-cases.csv) includes the exact Pytest node IDs. The [execution summary](test-execution-summary.md) explains the three result columns. A dash means the case was outside the targeted retest.

## Authentication

| ID | Precondition | Steps | Expected result | Initial | Retest | Regression |
| --- | --- | --- | --- | --- | --- | --- |
| TC-001 | Login page | Submit public demo credentials | Dashboard heading appears | Passed | — | Passed |
| TC-002 | Login page | Submit demo username and altered password | Invalid credentials alert | Passed | — | Passed |
| TC-003 | Login page | Leave username empty and submit | Required appears only for username | Passed | — | Passed |
| TC-004 | Login page | Leave password empty and submit | Required appears only for password | Passed | — | Passed |
| TC-005 | Login page | Submit the empty form | Both fields show Required | Passed | — | Passed |
| TC-006 | Login page | Log in and choose Logout | Login URL and both inputs return | Passed | — | Passed |

## PIM

TC-012 and TC-013 use separate unique IDs and names. After each case, verify one exact match, delete that synthetic employee and confirm an empty result.

| ID | Precondition | Steps | Expected result | Initial | Retest | Regression |
| --- | --- | --- | --- | --- | --- | --- |
| TC-007 | Signed in, Dashboard open | Navigate to PIM | Employee Information filter opens | Passed | — | Passed |
| TC-008 | Signed in, PIM open | Open Add Employee | Form heading and both name inputs appear | Passed | — | Passed |
| TC-009 | Signed in, Add Employee open | Omit first name and select Save | Only first name shows Required | Passed | — | Passed |
| TC-010 | Signed in, Add Employee open | Omit last name and select Save | Only last name shows Required | Passed | — | Passed |
| TC-011 | Signed in, Add Employee open | Omit both names and select Save | Both name fields show Required | Passed | — | Passed |
| TC-012 | Signed in, Add Employee open | Save a unique synthetic employee | Personal Details shows the submitted ID and names | Passed | — | Passed |
| TC-013 | Signed in, Add Employee open | Save a new synthetic employee, open Employee List and search by its ID | Exactly one row matches the ID and both names | Passed | — | Passed |
| TC-014 | Signed in, PIM open | Search for a random unused ZZ-prefixed ID | No rows and No Records Found | Passed | — | Passed |

## Navigation

| ID | Precondition | Steps | Expected result | Initial | Retest | Regression |
| --- | --- | --- | --- | --- | --- | --- |
| TC-015 | Signed in, Dashboard open | Open Admin | Admin heading and admin URL path | Passed | — | Passed |
| TC-016 | Signed in, Dashboard open | Open Leave | Leave heading and leave URL path | Failed | Passed | Passed |
| TC-017 | Signed in, Dashboard open | Open Time | Time heading and time URL path | Passed | — | Passed |
| TC-018 | Signed in, Dashboard open | Open Recruitment | Recruitment heading and recruitment URL path | Passed | — | Passed |
| TC-019 | Signed in, Dashboard open | Open Directory | Directory heading and directory URL path | Passed | — | Passed |
| TC-020 | Signed in, Dashboard open | Open Directory and select Dashboard | Directory opens first, then Dashboard heading and dashboard index URL | Failed | Passed | Passed |
| TC-021 | Signed in, Dashboard open | Search the sidebar for Direc | Admin and Directory initially visible, only Directory remains | Passed | — | Passed |

## Session

| ID | Precondition | Steps | Expected result | Initial | Retest | Regression |
| --- | --- | --- | --- | --- | --- | --- |
| TC-022 | Login page | Enter a dummy password without submitting | Field accepts the sample and uses the browser's password input type | Passed | — | Passed |
| TC-023 | Login page | Open Forgot Password | Reset Password heading, cancel button and reset request page URL | Passed | — | Passed |
| TC-024 | Login page | Open Forgot Password and select Cancel | Login URL, username and password inputs return | Passed | — | Passed |
| TC-025 | Fresh logged-out browser | Request the Dashboard URL directly before login | Redirect to login with both credential inputs visible | Passed | — | Passed |
