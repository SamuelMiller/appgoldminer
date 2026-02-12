# End-to-End Browser Testing Workflow

## 1. Overview & Constraints

**MANDATORY VERIFICATION THROUGH ACTUAL UI:**
Use browser automation tools to test complete user workflows end-to-end like a uman user.

**NEVER:**

- Use only curl commands or API testing
- Use JavaScript evaluation to bypass UI
- Skip visual verification
- Mark tests passing without thorough browser testing

## 2. Definition of Done (Validation Checklist)

Before marking a feature as passing, you must verify:

**Functionality:**

- ✅ Feature works through the UI completely
- ✅ Test complete user workflows/journeys, not isolated components
- ✅ Interact like a human (clicks, typing), not via console scripts
- ✅ Edge cases and error states handled gracefully

**Quality & Visuals:**

- ✅ Visual appearance matches specifications (Verify via screenshots)
- ✅ Check for UI bugs:
  - White-on-white text or poor contrast
  - Random characters displayed
  - Incorrect timestamps
  - Layout issues or overflow
  - Buttons too close together
  - Missing hover states
- ✅ Responsive design works on different screen sizes
- ✅ User experience is polished and professional
- ✅ No console errors or warnings in browser
- ✅ Performance is acceptable

## 3. Workflow Steps

### Step 0: Choose Feature

Look at requirements/design document and find the highest-priority feature to validate.

### Step 1: Verification

Run browser tests and capture screenshots.

### Step 2: Update Status

Only after thorough Successful browser testing with screenshots:

output message: pass

### Step 3: Document and Commit

```bash
git add .
git commit -m "Implement [feature name] - verified end-to-end

- Added [specific implementation details]
- Tested with browser automation (playwright)
- Screenshots captured in verification/
- Updated [feature_tracking_file]: marked test #X as passing
"
```

Repeat steps for each additional feature.
