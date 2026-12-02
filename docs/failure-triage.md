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

## Evidence excerpts

### 1_selector
```
E   playwright._impl._errors.TimeoutError: Locator.click: Timeout 30000ms exceeded.
E   Call log:
E     - waiting for locator("#login-btn")
```

### 2_test_data
```
E   playwright._impl._errors.TimeoutError: Locator.click: Timeout 30000ms exceeded.
E   Call log:
E     - waiting for locator("[data-test='add-to-cart-sauce-labs-backpack']")
```

### 3_environment
```
E   playwright._impl._errors.Error: Page.goto: net::ERR_NAME_NOT_RESOLVED at https://www.saucedemo.invalid/
E   Call log:
E     - navigating to "https://www.saucedemo.invalid/", waiting until "load"
```

## Same symptom, different cause
Failures 1 and 2 both end in a 30-second `Locator.click` timeout, so the error type alone does not separate a bad selector from a failed login. What differs is which locator timed out. In failure 1 it was the login button, so the test stopped at the first step. In failure 2 it was the add-to-cart button, which is only reachable after a successful login, so the test got past the first step but the user was never logged in. Where the failing locator sits in the flow tells me where the test stopped, and I check that before classifying a failure.
