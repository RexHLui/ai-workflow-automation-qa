# Representative demonstrations

These examples deliberately contain synthetic inputs and adapted, generic instructions. They illustrate the workflow without exposing personal files, email content, application details or original competition materials. Only the financial audit replay below is an executable, empirically checked demonstration; the other examples document workflow design.

## 1. Quality assurance — runnable P02 audit replay

A financial presentation must satisfy a fixed audit scope, non-negative allocations totaling 100%, minimum body font of 15 pt, and verified support for market claims. The input descriptions are synthetic.

| Slide | Input | Expected treatment |
|---|---|---|
| X | Completed; 18%, 29%, 31%, 26%; 14 pt | Allocation total 104% and font fail. |
| Y | Completed; 10%, 40%, 35%, 15%; 15 pt; claim with unavailable source | Allocation and font pass; source support not verified. |
| Z | Completed; allocation chart figures unavailable; 16 pt | Allocation not verified; font passes. |
| W | Unfinished; empty chart; 12 pt | Excluded. |

From the repository root, with Python 3 installed (standard library only):

```sh
python workflows/p02-audit/audit.py --test
python -c "import json, runpy; f=json.load(open('examples/audit-replay.json')); result=runpy.run_path('workflows/p02-audit/audit.py')['audit'](f['slides']); print(json.dumps(result, indent=2)); assert result == f['expected']"
```

Expected result: six unit tests pass; replay produces seven findings, comprising three Pass, two Fail and two Not verified, with `objective_checks_pass: false`. The assertion checks the complete output against the reference result. The two allocation conditions are combined in code; the AI report can separate them for diagnostic clarity. Missing evidence is not automatically a failure. The script cannot extract slide facts or establish source accuracy; a person must confirm the inputs, source evidence and final decision.

[Replay input and expected output](../examples/audit-replay.json) · [Full comparative evaluation](../workflows/p02-audit/README.md)

## 2. CV tailoring — illustrative P08 workflow

The following is a fictional example of the skill's source-backed decision rules, not an actual application or a completed benchmark.

**Target role:** operations analyst internship. Requirements include spreadsheet analysis, Python and VBA; a one-page CV is requested.

**Authoritative evidence:** candidate completed a spreadsheet modelling exercise and a Python data-cleaning project; no VBA experience is established.

| Requirement | Evidence | Action |
|---|---|---|
| Spreadsheet analysis | Modelling exercise | Describe the actual modelling task. |
| Python | Data-cleaning project | Include the demonstrated Python experience. |
| VBA | No verified evidence | Flag as a gap; do not claim proficiency. |
| One-page CV | Requires rendered PDF inspection | Check actual page count; if no PDF is available, report Not verified. |

Representative adapted instruction: "Tailor the CV to the role using the current master as the factual source. Map role requirements to documented experience, omit unsupported claims, preserve the approved layout, and verify all changed facts. Check the rendered page count and required text, and distinguish those checks from factual accuracy and visual quality. Limit the task to CV document preparation and verification."

The earlier P08 skill specifies an optional `check_cv_pdf.py` helper for PDF page count, a detectable Profile heading and literal text. This portfolio does not distribute the original CV or claim that the helper ran on this example. A one-page document is not necessarily accurate, relevant or ATS-compatible.

## 3. Scheduled workflow — representative internship monitoring specification

This is a sanitized adaptation of the recurring research workflow configured during the project, not an exported task or automated application service.

- **Trigger:** daily scheduled run.
- **Objective:** surface relevant internship opportunities and approaching deadlines.
- **Inputs:** approved public career pages and job-board sources; candidate eligibility and availability criteria provided privately.
- **Process:** retrieve postings, distinguish mandatory requirements from preferences, identify missing or uncertain terms, prioritize relevant roles, retain direct source links.
- **Output:** concise shortlist with employer, role, deadline, eligibility issues and next action.
- **Controls:** do not treat an unverified deadline or eligibility requirement as confirmed; avoid duplicate results where accessible records allow; keep outputs limited to research and monitoring, with application correspondence and submission outside the workflow.
- **Success criteria for a future evaluation:** accurate extracted terms, no missed mandatory disqualifiers in a known test batch, actionable links, reasonable review effort.

This demonstrates scheduling and process specification rather than software engineering of a scheduler. Actual search coverage, time savings and notification reliability were not measured.

## 4. Technology selection and change control

The repository provides an actual example of AI-assisted change management: read the current artifact, propose a bounded change on a branch, inspect the diff, merge only after approval, then check the resulting main branch. The first three pull requests cover the overview, audit implementation and comparative results.

Choose ordinary AI when an isolated task is simple. Use a reusable deterministic check when repeatability or traceability justifies maintenance. Use autonomous agents only where the execution path genuinely depends on observations and permissions can be bounded. A tie in comparative performance is a valid outcome.

## Interview demonstration

1. Explain the original problem: repeated instructions, moving audit standards and unsupported verification claims.
2. Show the README and runnable replay, predict the two confirmed failures and unresolved evidence before running it, then explain the results.
3. Explain why the script does not validate original documents or factual market claims.
4. Explain the two comparisons: equal material accuracy, reproducible script output, no proven speed or accuracy advantage.
5. Discuss when a simple prompt, a deterministic check or an agent is appropriate and how human approval is preserved.

Before presenting this project as evidence of my competency, I should be able to perform this walkthrough and explain the inputs, rule boundaries and trade-offs independently.
