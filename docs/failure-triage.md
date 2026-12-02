# Failure Triage Analysis

## Failure categories

| Category | Typical symptom | Investigation |
|---|---|---|
| Product defect | Application behavior differs from expectations | Reproduce and compare with requirements |
| Test-code defect | Incorrect locator or assertion | Inspect tests and page objects |
| Test-data defect | Invalid input data | Verify credentials and fixtures |
| Environment defect | Application cannot be reached | Check URL, network, and browser |
| Configuration defect | Incorrect settings or dependencies | Review pytest configuration |

## Captured failure experiments

### 1. Selector failure
Changed the login locator from `#login-button` to `#login-btn`.

**Observed:** Playwright timed out waiting for the incorrect locator.

**Classification:** Test-code defect.

### 2. Test-data failure
Changed the valid password in the login fixture.

**Observed:** The cart test could not find the expected add-to-cart element.

**Classification:** Test-data defect.

### 3. Environment failure
Changed the application URL to an invalid domain.

**Observed:** Playwright failed during navigation.

**Classification:** Environment/configuration defect.

## Investigation process
1. Identify the failing test.
2. Read the complete error.
3. Classify and reproduce the failure.
4. Apply the correction.
5. Rerun the affected test and full suite.
6. Record the evidence and resolution.
