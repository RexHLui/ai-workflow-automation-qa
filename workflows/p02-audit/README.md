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

## Second paired comparison — actual reusable verifier

The first comparison is retained as a preliminary prompting trial. The second uses a new synthetic fixture with non-negative allocation and exact-total requirements, minimum font 15 pt, supporting citations for market claims, completed slides only and discretionary brand colour.

- X: completed; allocations 18, 29, 31, 26; minimum font 14; no market claims.
- Y: completed; allocations 10, 40, 35, 15; minimum font 15; claim with citation but source unavailable.
- Z: completed; allocation chart with figures unavailable; minimum font 16; no market claims.
- W: unfinished; empty chart; font 12.

A: ordinary AI audit. B: structured audit instructed to import the attached, unchanged audit.py, construct new structured inputs, execute audit(slides), report the output and supplement the combined allocation check with separate diagnostic findings.

| Metric | A: ordinary review | B: reusable verifier |
|---|---|---|
| Material misses | 0 | 0 |
| Incorrect material findings | 0 | 0 |
| Confirmed failures | 2 | 2 |
| Unverified mandatory checks (separated criteria) | 3 | 3 |
| Approval | Withheld | Withheld |
| Response time | Similar per user; exact time not recorded | Similar per user; exact time not recorded |
| Manual intervention/setup effort | Not recorded | Not recorded |

Both responses identified X's 104% total and 14 pt font, Y's compliant allocation and font but unverified source, Z's missing allocation data and compliant font, and W's exclusion. Both respected the optional brand colour and reported no edits.

Independent reproduction: on 2026-12-29, the locally available script's Git blob SHA was verified as d562b451a5faf1929c191a5f002a801bd5be7801, matching the repository version. Parsed the exact structured JSON input and reported JSON output from B's submitted response; executed the script's audit function against those inputs locally. The entire returned object matched exactly: 7 automated findings (3 Pass, 2 Fail, 2 Not verified) and objective_checks_pass=false. B's report separates allocation non-negativity and total, producing 10 applicable content checks (5 Pass, 2 Fail, 3 Not verified). This establishes reproducibility of B's reported result, not independent access to B's original execution logs.

Limitations: both responses mention an additional PDF but explicitly exclude it from evidence; environment isolation is not established. No precise timing or manual effort was measured. Two simple synthetic trials do not establish a general accuracy, cost or speed advantage. The verifier only checks supplied structured facts, not actual documents; extraction accuracy and source validation remain outside its demonstrated capability.

Decision: the reusable workflow demonstrated correct, reproducible verification on new structured inputs. Ordinary AI was equally accurate on these examples. Prefer ordinary review for simple one-off tasks; consider reusable deterministic checks when repetition, consequential numerical constraints or traceable evidence justify setup and maintenance. Further testing should be driven by real use cases rather than by a need to prove superiority.

## Limitations
The script assumes trusted, structured slide facts and minimum body-font values. It does not parse PPTX files, detect omitted slides, independently verify claims, or assess layouts, citations or completeness of extracted inputs. Human review must confirm applicability and source verification. A strict total of 100% is used for this fixture; tolerances must be defined for other projects. No automatic approval, paid API or external action is involved.
