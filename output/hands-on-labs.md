# Progressive hands-on labs

Use synthetic data. All expected outcomes are predictions. Paper exercises
require no system. Use an authorized disposable development environment
for code and role tests. Never transmit payments. Record blocked steps as pending.

## 1 · Read a buffer

Take the fragment in [[record-buffers]]. Mark each field used after the
read. Remove the projected identifier on paper, predict the branch and
restore it. Compare a known account with a missing one in the debugger.
**Evidence:** two observations plus the reason a projection can mislead.

## 2 · Choose a join

Use groups A and B, with two customers in A. Draw the inner, outer,
existence and anti-join results from the group side. Compare with
[[select-and-joins]]. Add one customer to B and repeat.
**Pass:** the second existence result has two groups and the anti result is empty.

## 3 · Find the mismatch

On paper order five at 100 and receive four. Invoice five at 103 with
a 2 percent price tolerance. Record both discrepancies using
[[accounts-payable]]. Lower the price to 101. Trace the unresolved
quantity to [[product-receipts]]. **Pass:** explain why one check still fails.

## 4 · Exercise a boundary

Create the synthetic helper in [[xpp-fundamentals]] using the class name
in [[systest-framework]]. Compile the separate test and run it. Change
the comparison to inclusive, record the failing case, restore and rerun.
**Evidence:** both results and the executed test count.

## 5 · Trace a report

Design a fixture with two lines for vendor A and one for B. Specify a
blank filter meaning all permitted vendors. Compare contract, dataset
and rendered output for A and blank. Introduce a grouping mistake in a
paper design. **Pass:** explain where two rows became one. [[ssrs-reports]]

## 6 · Defend a release

Draft a release record for a new field. Include dependencies, compile,
target synchronization, a permitted user, a denied user and a repeated
task. Specify how to detect duplicates after a partial commit. Use
[[database-synchronization]], [[security-roles-duties-privileges]] and
[[batch-processing]]. **Pass:** identify every runtime check still unexecuted.

| Lab | Expected | Observed | Evidence or blocker | Retest date |
| --- | --- | --- | --- | --- |
| | | | | |

## Wiki sources

[[debugging-xpp]] · [[systest-framework]] · [[build-and-deployment]]
