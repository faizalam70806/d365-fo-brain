# X++ debugging checklist

## Reproduce

- [ ] Record build, target, company, role and a synthetic input.
- [ ] Write expected and observed behavior. Add a known negative case.
- [ ] Identify the entry point and execution context, including batch.
- [ ] Verify deployed model and symbols. Set an early breakpoint.

## Isolate

- [ ] Compare input parameters with the caller on the stack.
- [ ] Step across the read. Inspect selected fields, identifier and company.
- [ ] Check join cardinality and effective filters before altering data.
- [ ] Record transaction level at selection and write.
- [ ] Capture the first exception and Infolog evidence. For batch inspect task history.

## Prove the fix

- [ ] Rerun both inputs under the intended role.
- [ ] Verify persisted state or rollback independently of messages.
- [ ] Repeat the operation to detect duplicate effects.
- [ ] Remove temporary instrumentation and redact any retained evidence.

| Input | Expected | First divergence | Change | Observed after retest |
| --- | --- | --- | --- | --- |
| Positive | | | | |
| Negative | | | | |

## Wiki sources

[[debugging-xpp]] · [[record-buffers]] · [[transactions-and-exceptions]] · [[batch-processing]] · [[security-roles-duties-privileges]]
