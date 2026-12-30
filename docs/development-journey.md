# Development journey and workflow design

## Problem and objective

I developed this independent learning and portfolio project through academic and career-related tasks in December 2026. My problem was not simply how to obtain better prompts: conventional AI use often required repeated instructions, inconsistent review and avoidable rework. My objective was to design repeatable, appropriately controlled workflows and establish what can actually be verified.

| Observed problem in prior personal workflows | Design response |
|---|---|
| Audits included unfinished sections or introduced new standards after work was completed. | Fix the scope, acceptance criteria and source version before review (P01/P02). |
| Revisions introduced unrelated changes or formatting regressions. | Protect satisfactory content and check affected areas after revisions (P03). |
| Reviews sometimes implied verification without showing evidence. | Separate confirmed failures, passes and unverified checks; calculate or test objective requirements. |
| Reusing an older CV could miss confirmed experience updates. | Use an authoritative master CV and map changed claims to evidence (P08). |
| Repeated prompting and information retrieval consumed attention. | Store reusable procedures, organize task context, and schedule defined recurring research and monitoring. |

These are observations motivating the project, not measured error rates. No organization-wide process improvement is claimed.

## From prompts to reusable procedures

The Personal AI Prompt Library evolved from V1.0 (eight procedures, 21 December 2026) to V1.1 (P09 learning procedure added, 26 December) and V1.2 (targeted revisions, 28 December). The library is a versioned Markdown reference; procedure IDs are shorthand for instructions, not native executable commands. Short invocations depend on successful context retrieval.

| ID | Purpose |
|---|---|
| P01 | Specify tasks and execute proportionately. |
| P02 | Audit completed work against fixed criteria and evidence. |
| P03 | Implement approved changes without regressions. |
| P04 | Research claims using proportionate evidence checks. |
| P05 | Compare meaningful alternatives and trade-offs. |
| P06 | Diagnose failed interactions and select the smallest effective intervention. |
| P07 | Screen internship eligibility, actual work and relevance. |
| P08 | Tailor CVs to roles while verifying factual claims and layout. |
| P09 | Develop transferable, independently verifiable competency with AI assistance. |

The library explicitly requires evidence rather than claiming checks were performed, and proportionate use rather than applying all nine procedures to every task. V1.2 was reviewed as a design; full behavioural validation of all nine procedures is not established. See [representative demonstrations](demonstrations.md) for sanitized, adapted examples, not a full release of the private library.

## Context and work organization

Global guidance governs common response quality and judgment. Project-specific instructions narrow the domain, objectives, source documents and workflow. Dedicated conversations organize implementation; a coordinating learning hub maintains priorities and completed progress. Versioned files provide authoritative references for important claims, and GitHub stores durable project artifacts and review history.

A workflow begins with the current request and source version, checks whether existing context is sufficient, then chooses the appropriate procedure and execution method. When a source is unavailable, retrieval failure is disclosed instead of silently substituting an outdated document. AI-assisted repository changes are made on branches, inspected via pull requests and merged after human review. This has been used in this repository, not merely proposed.

Limitations: model context and cross-chat retrieval may be incomplete. Instructions are not guaranteed to be followed. Persistent records, explicit source selection and human review are needed for consequential work. A comprehensive automated context-management system was not built.

## Learning philosophy and individual responsibility

My development approach changed from broad AI-tool exploration toward practical problem formulation, selective competency and demonstrable evidence. P09 emphasizes deep independent understanding of business and analytical foundations, practical competency with workplace tools, and functional awareness of emerging technologies unless deeper implementation is justified.

AI can tutor, assist implementation and perform routine checks. The learner must be able to select methods, explain assumptions, interpret outcomes, modify and troubleshoot the solution, and detect errors. Independent assessments remain separate from AI-assisted applications. No AI-generated artifact is treated as proof of independent technical mastery.

In this project, I selected the problem, refined requirements and procedures through feedback, ran the comparative chats, supplied responses and reviewed repository changes. I used AI to assist with project documentation, coding, testing, evaluation and repository operations. I do not claim to have written all the software independently.

## Recurring workflows and automation

I configured personal scheduled workflows for internship monitoring, professional/industry learning materials, AI capability updates, business news and university inbox review. These are hosted scheduled tasks, not a custom-built automation engine. Configuration and run records were available in the project context; a representative sanitized specification appears in [demonstrations](demonstrations.md).

Design decisions: use a schedule for predictable recurring research, separate different objectives, identify deadlines and uncertainties, and avoid duplicate alerts. The documented outputs are research and monitoring results for human review. Job application correspondence and submission are outside the scope of this project. Actual coverage, accuracy, time savings and delivery reliability have not been benchmarked. Account access, current data, permissions and plan limits can affect execution.

## Capability exploration and technology selection

I explored model selection, connected tools, file and data analysis, Work/Codex, cloud browsing and computer use, scheduled tasks, agent concepts, skills, GitHub and source-grounded research. The checklist is an awareness reference, not a compulsory curriculum or certification.

Use the simplest suitable solution: ordinary AI for one-off interpretation; deterministic formulas or scripts for stable numerical rules; agentic execution when intermediate observations genuinely determine next actions. GitHub was selected for traceable changes, not as evidence of advanced programming. Source-grounded notebook tools were explored but not adopted as a default because of overlap with the established workflow. Separate paid APIs, custom agent infrastructure and low-code platforms were not needed for the implemented pilot.

Troubleshooting examples: incomplete checklist retrieval led to maintaining explicit records rather than guessing historical entries; the first comparative audit instructed Python use but did not require the repository script, so the evaluation was reset with an attached unchanged script and new inputs; extra document context appeared in both chats and was excluded from reported evidence, but strict isolation was not established.

## Agent Skills and programmatic verification

P02 and P08 were packaged as reusable skill definitions with optional Python helpers in earlier work. They are distinct from the repository's financial audit prototype.

| Capability | Evidence and boundary |
|---|---|
| P02 quality audit | Earlier development records report a packaged skill with a numerical helper (`check_exact.py`) and 10/10 helper tests. Package and historical test logs were not re-inspected for this portfolio release; native skill loading and execution remain unverified. The repository's separate `audit.py` implementation is directly available and independently runnable. |
| P08 CV tailoring | The skill definition specifies a source-backed master CV, role requirements, verified claims and a read-only PDF helper (`check_cv_pdf.py`) for page count, Profile heading and optional literal text. The documented P08 scope is CV tailoring and verification, not application correspondence or submission. Native skill activation, helper execution on those CVs, comparative performance and hiring outcomes are not established here. |
| Programmatic verification | Use objective checks when requirements are explicit; preserve evidence and disclose unknowns. File extraction, semantic truth, visual quality and business judgment cannot be inferred solely from arithmetic, page counts or literal text. |

No original CVs, job applications, private documents or credentials are included. The demonstrations are fictional or sanitized and do not imply employer adoption.

## Ongoing development log

I will extend this record when I make a meaningful workflow change or evaluate a new technology. Each entry should identify the date, actual problem, previous approach, intervention and rationale, evidence or test results, limitations, and the decision to adopt, revise or reject the change. I will distinguish proposed ideas from implemented and tested capabilities. For longer experiments, I will link to a separate sanitized evaluation record rather than duplicating results here. This is a lightweight record of decisions, not a requirement to run experiments or update the repository on a fixed schedule.

See [future scope](../README.md#future-scope) for possible extensions beyond my personal workflows.
