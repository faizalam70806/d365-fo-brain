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

## 7 · Close January on paper

One item, valued by FIFO. No marking, charges or opening stock. Every
receipt and the issue are already invoiced.

| Date | Event | Warehouse | Quantity | Unit cost |
| --- | --- | --- | ---: | ---: |
| 5 January | Receipt | A | 10 | 20.00 |
| 12 January | Receipt | A | 10 | 26.00 |
| 15 January | Receipt | B | 5 | 35.00 |
| 20 January | Issue | A | 14 | ? |

Work through the four parts before opening the answers.

1. **Cost it.** Warehouse is financially tracked. Find the posted cost of
   the issue, its cost after inventory close, and the adjustment.
   Use [[inventory-costing]].
2. **Change one switch.** Repeat with warehouse *not* financially
   tracked. Say which figures change and why. Use [[inventory-dimensions]].
3. **Pick the account.** The profile has a Table line for V-100 (200110),
   a Group line for DOM (200120) and an All line (200100). V-200 is in
   DOM and V-300 is in no listed group. Name the account for each of the
   three vendors. Use [[posting-profiles]].
4. **Handle a late invoice.** Inventory close has run through 31 January
   and the period is on hold. On 3 February an invoice for a stocked item
   arrives, dated 28 January. List what blocks it, and what the team must
   undo to post it in January. Use [[period-close]].

<details>
<summary>Answers</summary>

| Part | Running average | Posted cost | After close | Adjustment | Stock value left |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 · Tracked by warehouse | 23.00 (A only) | 322.00 | 304.00 | −18.00 | A 156 + B 175 = 331 |
| 2 · Not tracked | 25.40 (A and B) | 355.60 | 304.00 | −51.60 | 331 |

- **Part 1:** FIFO takes 10 at 20.00 and 4 at 26.00.
- **Part 2:** the estimate now includes the expensive units in B, so the
  adjustment grows. The final cost matches here only because the two
  oldest receipts cover the issue in both cases.
- **Part 3:** V-100 posts to 200110, V-200 to 200120 and V-300 to 200100.
- **Part 4:** two things block it, the period status and the inventory
  close. Reopen the period and reverse that close, post the invoice, then
  run inventory close again and put the period back on hold. The other
  choice is to leave January closed and agree on a February posting date.

</details>

**Pass:** explain why the adjustment differs between parts 1 and 2 while
the final cost does not.

| Lab | Expected | Observed | Evidence or blocker | Retest date |
| --- | --- | --- | --- | --- |
| | | | | |

## Wiki sources

[[debugging-xpp]] · [[systest-framework]] · [[build-and-deployment]] · [[inventory-dimensions]] · [[inventory-costing]] · [[posting-profiles]] · [[period-close]]
