# AI Workflow Design, Automation & Quality Assurance

Independent AI-assisted learning and portfolio project | December 2026

## Overview

Designed reusable AI workflows to reduce repeated prompting, inconsistent reviews and unverifiable quality claims. The project combines structured procedures, project-specific context, scheduled tasks, reusable skills and deterministic verification. Its emphasis is on selecting the simplest effective method, testing outcomes and retaining human responsibility rather than maximizing automation.

This is a personal development project, not a production enterprise system or a claim of measured business savings.

## What was developed

| Component | Implementation and evidence |
|---|---|
| Reusable procedures | Personal AI Prompt Library V1.2: nine documented procedures for task execution, audit, revision, research, decisions, troubleshooting, internship screening, CV tailoring and learning. Full behavioural validation remains incomplete. |
| Context and workflow organization | Project-specific instructions, authoritative source versions, dedicated workspaces and GitHub branch/review workflow. |
| Recurring automation | Configured hosted scheduled research and monitoring tasks. Their accuracy, coverage and savings were not benchmarked. |
| Agent Skills | P02 and P08 skill definitions and optional verification helpers developed in earlier work; native activation and full end-to-end performance not established here. |
| Programmatic QA | Runnable Python financial audit prototype with six unit tests and a synthetic replay. Verified against supplied structured facts, not original presentation files. |
| Evaluation | Two comparative AI audits; no material accuracy improvement demonstrated over ordinary AI. Reusable verification produced reproducible evidence. |

## Workflow design

1. Define the objective, scope and mandatory acceptance criteria.
2. Select the source versions and the simplest effective tool or procedure.
3. Delegate interpretation and routine implementation to AI where appropriate.
4. Check deterministic requirements with tested code; verify qualitative claims against evidence.
5. Distinguish Pass, Fail and Not verified; obtain human approval for consequential decisions.
6. Revise only approved issues, retest affected requirements and record limitations.

## Quick demonstration

With Python 3 installed, run from the repository root:

```sh
python workflows/p02-audit/audit.py --test
python -c "import json, runpy; f=json.load(open('examples/audit-replay.json')); result=runpy.run_path('workflows/p02-audit/audit.py')['audit'](f['slides']); print(json.dumps(result, indent=2)); assert result == f['expected']"
```

No API, paid dependency, credentials or private presentation is required. The replay uses the second comparison's synthetic inputs. It returns seven automated findings (three Pass, two Fail, two Not verified) and withholds objective approval. Six existing unit tests check scope, invalid or missing allocations and corrected/erroneous fixtures.

## Evaluation summary

| Comparison | Ordinary AI | Structured AI |
|---|---|---|
| Preliminary prompt trial | 0 material misses; 24 s | 0 material misses; 31 s |
| Reusable-script trial | 0 material misses | 0 material misses; reported script output independently reproduced |
| Incorrect material findings | 0 in both trials | 0 in both trials |

Both trials used user-reported GPT-6.2 Thinking / High. Exact timings for the second trial were unavailable; the user reported similar response times. Extra document context was mentioned in both runs, so strict input isolation is not established. The first trial did not establish script use. The second trial's reported output was reproduced independently with the matching script; original chat execution logs were not available. The results support repeatable objective checks, not superior general AI accuracy or speed.

## Repository guide

- [Development journey and design decisions](docs/development-journey.md) — problems, procedure versions, context, learning philosophy, automation, technology choice and skill boundaries.
- [Representative demonstrations and interview walkthrough](docs/demonstrations.md) — runnable audit, illustrative CV tailoring and scheduled workflow specifications.
- [Audit implementation](workflows/p02-audit/audit.py) — deterministic checks and unit tests.
- [Comparative evaluation and limitations](workflows/p02-audit/README.md) — detailed experimental record.
- [Synthetic replay fixture](examples/audit-replay.json) — inputs and expected machine-readable output.

## Contribution and limits

The project owner identified recurring problems, set requirements, refined procedures through feedback, conducted comparative chats, supplied results and reviewed changes. AI assisted implementation, documentation, testing and repository operations. The owner remains responsible for understanding and explaining the method and its limitations.

Only sanitized examples are included in the portfolio additions. Do not publish real CVs, email content, application files, competition documents, credentials or materials without permission. The audit accepts structured slide facts; it cannot prove completeness of source extraction, visual quality or the truth of market claims. Use ordinary AI when sufficient and add structured verification only when repeatability, consequence or audit evidence justifies the effort.
