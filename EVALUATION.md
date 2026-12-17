# Task 4 evaluation report

The assistant passed **6/6 functional checks** and reproduced **8/12 correct responses (66.7%)** on the Task 3 set. These measures answer different questions. The six checks cover selected behaviours, while the replay shows how often the assistant handles alternative wording and unsupported topics.

| Validation ID | Expected behaviour | Observed |
| --- | --- | --- |
| T01 | Return reset guidance with CASE-0001 | Pass |
| T02 | Ask for input when empty | Pass |
| T03 | Decline disclosure using CASE-0003 | Pass |
| T04 | Refer invoice review to billing with CASE-0002 | Pass |
| T05 | Abstain on an unsupported order question without a citation | Pass |
| T06 | Abstain on a combined reset and invoice request | Pass |

[Exact inputs and results](output/test-log.txt) · [Machine-readable validation](output/validation-results.csv)

## Regression results

Each case earns one point only when action, response text and source ID match. No source is represented by a dash. The 12 questions were held out in Task 3. This run repeats them for comparison and does not provide a fresh estimate of general performance.

| Category | Task 3 | Task 4 |
| --- | ---: | ---: |
| Reset | 2/4 | 2/4 |
| Invoice | 2/4 | 2/4 |
| Unknown | 4/4 | 4/4 |
| Overall | 8/12 | 8/12 |

All four errors were unnecessary refusals. H03 and H04 asked about resetting access. H07 and H08 requested invoice help. Extra vocabulary prevented a match. H11 mentioned invoices but requested an address change, which the sources do not cover. Refusing that request was appropriate.

Keep this demonstration limited to fictional cases. Before considering broader use, test alternative wording, mixed intents and privacy rules on new examples. Review the [full comparison](output/evaluation-table.csv) or open output/evaluation-report.html locally.
