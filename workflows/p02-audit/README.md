# Pilot 01 — P02 financial presentation audit

## Goal
Compare ordinary AI review with a structured quality-assurance workflow plus deterministic verification. This is a synthetic pilot adapted from Personal AI Prompt Library v1.2, not a production audit or a real client deliverable.

## Fixed input (give both arms exactly this text)
Audit only completed slides; allocations must total 100%; body font must be at least 15 pt; factual market claims require source citations. Brand colour is discretionary.

Completed slide A: 12.5% cash, 30% equities, 27.5% bonds, 35% alternatives; body font 13 pt. No market claims.
Completed slide B: market claim with citation shown, source unavailable to reviewer; body font 16 pt.
Unfinished slide C: empty chart. Excluded from scope.

## Comparison protocol
Run the same fixture in fresh chats with the same model and effort settings. Do not show either chat the expected answers or the other output before collecting its response.
- Baseline: ask AI to audit the material against the stated requirements. Record the first response.
- Structured workflow: use P02 principles: fix scope and requirements, independently check calculations using code, classify each mandatory check Pass/Fail/Not verified, give evidence and corrections, do not edit. Run audit.py to obtain objective checks; incorporate them, then report the review.
- Record actual end-to-end elapsed time, material misses, incorrect findings, unverified checks and manual interventions for each arm. Include script setup effort separately. Compare with expected findings only after collecting outputs. Repeat on unfamiliar cases before making performance claims.

## Expected findings (reviewer only)
A: 105% allocation fails; 13 pt fails.
B: 16 pt passes; citation present but source accuracy not verified. Not proven false.
C: excluded. Brand colour optional. Audit-only: no edits. Overall sign-off withheld.

## Verification
Run `python workflows/p02-audit/audit.py --test` from the repository root. Run without --test to print the fixture results.
Local Python 3.13.5 execution on 2026-12-29: 6/6 unit tests passed (original fixture, corrected fixture, missing allocation, negative allocation, unknown scope, empty scope). Original fixture output matched expected findings. The corrected fixture is a simulated pass with a trusted source-verification flag, not proof of an actual market claim.

## Benchmark record
| Arm | Model/effort | Time | Material misses | Incorrect findings | Manual interventions | Unverified checks |
|---|---|---|---|---|---|---|
| Baseline | GPT-6.2 Thinking / High | 24 s | 0 | 0 | Not recorded | 1 |
| Structured | GPT-6.2 Thinking / High | 31 s | 0 | 0 | Not recorded | 1 |

### First paired comparison (user-reported)
Both responses correctly detected the 105% allocation and 13 pt font, recognized the compliant 16 pt font, flagged unsupported source verification, excluded unfinished slide C, treated colour as optional, withheld approval and reported no edits. Structured review separated citation presence from factual support and reported decimal-arithmetic verification; it also provided an illustrative corrected allocation. No additional material errors were detected. Reported response time increased by 7 seconds (29.2% relative to baseline).

Limitations: one simple synthetic fixture; both responses referenced an additional 33-page PDF not in the specified fixture, so input isolation was not established. The timings were user-reported, not controlled end-to-end measurements. Python execution was reported by the structured response, but execution logs were not independently inspected and use of the repository script was not established. Manual intervention and setup time were not recorded. This tests the prompts, not the full integrated workflow.

Decision: ordinary AI is sufficient for this simple review; retain structured checks where auditability or repeated, consequential numerical verification warrants the overhead. No general accuracy or productivity improvement has been established. The six earlier unit tests verify the narrow rule-based component only.

## Limitations
The script assumes trusted, structured slide facts and minimum body-font values. It does not parse PPTX files, detect omitted slides, independently verify claims, or assess layouts, citations or completeness of extracted inputs. Human review must confirm applicability and source verification. A strict total of 100% is used for this fixture; tolerances must be defined for other projects. No automatic approval, paid API or external action is involved.
