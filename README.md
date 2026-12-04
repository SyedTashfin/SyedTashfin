<div align="center">

# Syed Mohammad Shah Mostafa (Syed Tashfin)

### Applied AI & Platform Engineer in Paris, France

LLM systems · Retrieval-Augmented Generation (RAG) · AI agents · Backend engineering · Kubernetes · Observability

Open to English-speaking AI engineering, backend and platform engineering roles in Paris and remote.

[Portfolio](https://syedtashfin.com) · [Case studies](https://syedtashfin.com/case-studies) · [Open-source contributions](#open-source) · [Teaching portfolio](https://syedtashfin.com/teaching) · [LinkedIn](https://www.linkedin.com/in/syed-mostafa) · [Email](mailto:syed@syedtashfin.com)

</div>

I am an AI engineer and English-medium AI and computer science lecturer (intervenant en intelligence artificielle et informatique, cours en anglais) based in the Paris region. My engineering work focuses on reliable LLM applications, RAG, agent systems and the infrastructure that supports them.

**Selected merged upstream work:** [Model Context Protocol TypeScript SDK #2862](https://github.com/modelcontextprotocol/typescript-sdk/pull/2862) and [OpenTelemetry browser #429](https://github.com/open-telemetry/opentelemetry-browser/pull/429). [See the verified contribution record below.](#open-source)

[![Applied AI engineering and the platform work underneath it](assets/platform-engineering-banner.gif)](https://syedtashfin.com/case-studies)

## What I do

Applied AI engineer focused on LLM systems — retrieval, agents, tool calling, evaluation — running on local or self-hosted infrastructure rather than external inference APIs, with the backend, CI/CD, Kubernetes and telemetry work that keeps them in production. Work follows a single delivery path, so everything can be reviewed, released, observed and rolled back:

```text
code → tests → immutable artifact → reviewed GitOps → runtime → telemetry → rollback
```

Public work is grouped below by domain; each project is labeled by scope so the evidence stays honest.

## Key case studies

The strongest proof is in the written studies — each maps a real system to what was built, how it was verified, and what it cost:

- **[OpsPilot — Local-First AI Operations Copilot](https://syedtashfin.com/case-studies/opspilot-local-first-ai-operations-copilot)** — RAG over runbooks with bounded, fail-closed LLM calls and Langfuse tracing.
- **[LLM Council — Local Multi-LLM Orchestrator](https://syedtashfin.com/case-studies/llm-council-local-multi-llm-orchestrator)** — local Ollama inference behind an authenticated gateway, anonymized peer review and chairman synthesis.
- **[Linguistic Communication — Public Platform, LC Academy & Operations](https://syedtashfin.com/case-studies/linguistic-communication-edtech)** — WordPress → versioned Next.js catalogue (299 SSG pages), staging/prod delivery on one VPS, and the LC Academy multi-agent classroom.
- **[LC Website & Network Security Hardening](https://syedtashfin.com/case-studies/lc-website-security-hardening)** — audit → remediation → verification on LC's production Next.js platform: retired the live HTML uploader, sandboxed embedded content, bounded the lead APIs, 13/13 hardened tests.
- **[Multi-Tenant GitOps Platform](https://syedtashfin.com/case-studies/cicd-gitops-multitenant-kubernetes-saas)** — CI → immutable image → reviewed GitOps → Argo CD → Prometheus-gated rollouts → rollback, on a multi-tenant Kubernetes model.
- **[Secure Teacher Onboarding & Document Pipeline](https://syedtashfin.com/case-studies/secure-teacher-onboarding-document-pipeline)** — NAS + Cloudflare + local-API document pipeline for LC teacher onboarding.

## Backend, local AI & agent systems

A recurring thread is **local AI**: self-hosted inference (Ollama serving a 30B Qwen model) behind an authenticated OpenAI-compatible gateway bound to loopback, agent workflows orchestrated through Hermes gateways — including fixing a tool-call defect and validating real agent tool execution — and bounded workflows built on LangGraph and LangChain rather than dependent on external inference APIs.

| Project | Scope | Engineering signal |
| --- | --- | --- |
| [Thales Optronic Video Indexing](https://github.com/SyedTashfin/Thales-optronic-video-indexing) | Academic collaboration | FastAPI, Celery/Redis, frame sampling, YOLO, OCR, Whisper transcription, semantic search, JSON/PDF/CSV reporting. |
| [Local Multi-LLM Orchestrator](https://github.com/SyedTashfin/Local-Multi-LLM-Orchestrator) | Personal systems project | Local Ollama services (30B Qwen), anonymized peer review, chairman synthesis, strict JSON/Zod contracts, SQLite run history, health/latency observability. |
| [OpsPilot](https://github.com/SyedTashfin/OpsPilot) | Personal systems project | Local-first RAG operations copilot: evidence collection across logs/metrics/deployments/runbooks, bounded structured LLM calls, persisted investigation steps, Ollama/Gemini provider boundaries, typed contracts, fail-closed validation, Langfuse tracing. |
| [LC Academy (OpenMAIC)](https://github.com/linguisticcom/OpenMAIC) | Employer org — deployed | AI-assisted multi-agent classroom adapted from an open-source system, with organisation-aware access control and teacher review/publishing workflows. |

## Platform & delivery

| Project | Scope | Engineering signal |
| --- | --- | --- |
| [Multi-Tenant GitOps Platform Lab](https://github.com/SyedTashfin/Outsight-MultiTenant-GitOps-Lab) | Production-style lab | GitHub Actions, multi-arch GHCR images, Helm overlays, Argo CD reconciliation, Prometheus-gated Argo Rollouts, RBAC, NetworkPolicy, Grafana + Loki. [Case study](https://syedtashfin.com/case-studies/cicd-gitops-multitenant-kubernetes-saas) |
| [Cloud Analytics ML Pipeline](https://github.com/SyedTashfin/Cloud-Analytics-ML-Pipeline) | Production-style data lab | Config-driven PySpark ingestion, feature engineering, MLlib training/evaluation, dashboard artifacts, local-to-GCP Dataproc parity. |
| LC production infrastructure | Employer org — documented | WordPress → versioned Next.js/TypeScript catalogue (299 SSG pages), separate staging/prod GitHub Actions paths on one VPS, incident recovery. Covered in the [engineering brief](assets/from-commit-to-observable-rollback.pdf). |

## Security engineering

| Project | Scope | Engineering signal |
| --- | --- | --- |
| [ISO 27001 Lab](https://github.com/SyedTashfin/ISO-27001-Web-App) | Deployed learning product | Bilingual Next.js platform for evidence, risk treatment, SoA, audit, nonconformity, Annex A controls, mock-exam practice. |
| [Lightweight Authentication for LIN/CAN Probes](https://github.com/SyedTashfin/Lightweight-Authentication-for-LIN-CAN-Probes) | Research prototype | Message-authentication scheme for automotive LIN/CAN buses. |
| [Bangladesh E-Voting](https://github.com/SyedTashfin/Bangladesh-E-Voting) | Research prototype | Blockchain e-voting with Solidity, React and Web3.js — cast-as-intended integrity. |

## Products & apps

| Project | Scope | Engineering signal |
| --- | --- | --- |
| [ATouPay](https://github.com/SyedTashfin/AtouPay) | Product MVP | Expo/React Native client, Fastify API, Firebase identity/data, backend-owned critical writes, receipts, recovery, provider boundary for payments. |
| [SyntaxMap](https://github.com/SyedTashfin/Syntax-Map) | Teaching product | Interactive classroom tool for English grammar practice, built and used at Linguistic Communication. |

## Open-source

Work lands upstream in maintained projects. Each entry states its real status — nothing is presented as merged before it is.

| Contribution | Status | What changed |
| --- | --- | --- |
| **[MCP TypeScript SDK #2862](https://github.com/modelcontextprotocol/typescript-sdk/pull/2862)**<br>`fix(client): preserve _meta on input_required results` | **Merged** · shipped in [`@modelcontextprotocol/client@2.2.0`](https://www.npmjs.com/package/@modelcontextprotocol/client) | A server's result-level `_meta` (including the `serverInfo` stamp) was dropped before an `allowInputRequired: true` caller could see it — the 2026-07-28 decode seam rebuilt the payload from `inputRequests` and `requestState` only. Traced the loss to both decode sites, passed the field through, added regression tests that fail unpatched. [commit](https://github.com/modelcontextprotocol/typescript-sdk/commit/e780e13869ad419a864b669bd5fa9702cfb36b14) |
| **[OpenTelemetry browser #429](https://github.com/open-telemetry/opentelemetry-browser/pull/429)**<br>`feat(instrumentation): add Long Animation Frames instrumentation` | **Merged** · 11 Nov 2026 · shipped in [`@opentelemetry/browser-instrumentation@0.12.1`](https://www.npmjs.com/package/@opentelemetry/browser-instrumentation) (17 Nov 2026) | Long Animation Frames instrumentation for the OpenTelemetry browser SDK — the successor to the Long Tasks API browsers are retiring, built against the maintainers' open replacement issue. 1,092 lines across 12 files, 598 of them tests for the 200-entry buffer, re-enable behaviour and the observer lifecycle. It also closes the loop on the long-task package, whose deprecation I opened as [#3669](https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3669). [commit](https://github.com/open-telemetry/opentelemetry-browser/commit/d42e5e3978c770cab7c3474784275b92dbed1890) |
| **[OpenTelemetry JS contrib #3669](https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3669)**<br>`fix(instrumentation-long-task): deprecate package` | **Merged** · 19 Nov 2026 · release pending | Deprecation notice, runtime warning and regression test for the long-task package ahead of its removal. |
| **[OpenTelemetry JS contrib #3788](https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3788)**<br>`test(instrumentation-aws-sdk): make three silent-pass tests assert their failure paths` | In review | Three AWS SDK instrumentation tests passed whether or not the behaviour they describe worked: a matcher that was never chained, error-path assertions stranded inside a `catch`, and six streaming tests that exited early — which the test runner counts as a pass. Each now fails when the behaviour breaks. |

| **[GitGuardian ggshield #1635](https://github.com/GitGuardian/ggshield/pull/1635)** | **Merged** | Replay pushed refs to the local hook and ggshield. |
| **[Praxi-Bot #447](https://github.com/emreocell/Praxi-Bot/pull/447)** | **Merged** | Map catalog secrets to the variable and header read by the server. |
| **[Praxi-Bot #445](https://github.com/emreocell/Praxi-Bot/pull/445)** | **Merged** | Add MCP header secret templates, including the GitHub entry. |
| **[Praxi-Bot #441](https://github.com/emreocell/Praxi-Bot/pull/441)** | **Merged** | Refresh stale catalog pins and follow the Todoist rename. |
| **[Praxi-Bot #438](https://github.com/emreocell/Praxi-Bot/pull/438)** | **Merged** | Replace archived GitLab and Brave Search MCP packages. |

**Contribution snapshot (4 December 2026):** 8 merged external pull requests and 5 open external pull requests, based on GitHub search for this account. See [merged PRs](https://github.com/pulls?q=is%3Apr+author%3ASyedTashfin+is%3Amerged+-user%3ASyedTashfin) and [open PRs](https://github.com/pulls?q=is%3Apr+author%3ASyedTashfin+is%3Aopen+-user%3ASyedTashfin).

Other open upstream work (not merged):

- [MCP TypeScript SDK #3245](https://github.com/modelcontextprotocol/typescript-sdk/pull/3245) — preserve resumption token when a resumed stream ends before an event with an ID.
- [OpenTelemetry Python GenAI #1079](https://github.com/open-telemetry/opentelemetry-python-genai/pull/1079) — Agno token usage and cached prompt tokens.
- [Mistral Common #358](https://github.com/mistralai/mistral-common/pull/358) — drop images and audio from messages removed by truncation.
- [OpenTelemetry Python GenAI #871](https://github.com/open-telemetry/opentelemetry-python-genai/pull/871) — parse a file-like Bedrock request body.

Process: reproduce the issue → propose a focused change → sign the CLA → iterate with maintainers → land. One earlier attempt, [Grafana MCP #1166](https://github.com/grafana/mcp-grafana/pull/1166), was closed as won't-fix — the maintainer prefers the HTTP transport for that case.

## Security hardening

A proportionate security baseline applied to Linguistic Communication's public Next.js platform, validated in staging then production:

- **Retired the live HTML uploader** in favour of Git-reviewed publication.
- **Sandboxed embedded content** without `allow-same-origin`.
- **Bounded the two lead APIs** (`quiz-lead`, `b2b-diagnostic-lead`): content-type checks, 64 KB body cap, field/array limits.
- **Bot and abuse controls:** honeypot, minimum completion time, short-window duplicate suppression, SMTP rate limits.
- **Edge identity and headers:** trusted client-IP restoration behind Cloudflare, baseline security headers, CSP report-only, disabled `X-Powered-By`, Nginx body/rate limits, `security.txt` + data-handling policy.
- **Evidence:** a baseline-vs-hardened scenario harness (13/13 hardened tests pass; primary runtime/static classes 1/14 → 14/14) plus staging and production validation.

Full write-up: [LC Website & Network Security Hardening — audit → remediation → verification](https://syedtashfin.com/case-studies/lc-website-security-hardening).

## Engineering focus

| Platform delivery | Backend systems | Observability & AI |
| --- | --- | --- |
| Linux · Docker · Kubernetes · Helm · Argo CD · GitHub Actions | TypeScript · Python · FastAPI · Fastify · PostgreSQL | OpenTelemetry · Prometheus · Grafana · LangGraph · LangChain · RAG · pgvector · Ollama |

## Teaching & technical education

I teach AI, Python programming, data analytics, computer science, cybersecurity and digital skills in English in higher-education settings in the Paris region. My teaching portfolio describes the modules, course design and practical classroom work.

- [Teaching portfolio — English-medium AI & computer science lecturer in Paris](https://syedtashfin.com/teaching)
- [Freelance-Teaching repository](https://github.com/SyedTashfin/Freelance-Teaching) — teaching microsite source.

## Get in touch

Open to applied-AI, LLM-systems, backend and platform roles — Paris or remote. The fastest read is the [six-page engineering brief](assets/from-commit-to-observable-rollback.pdf); the deepest is the [portfolio evidence map](https://syedtashfin.com/evidence-map).

[Email](mailto:syed@syedtashfin.com) · [LinkedIn](https://www.linkedin.com/in/syed-mostafa) · [Portfolio](https://syedtashfin.com) · [Teaching portfolio](https://syedtashfin.com/teaching)

<div align="center">

![Contribution activity](https://raw.githubusercontent.com/SyedTashfin/SyedTashfin/output/github-contribution-grid-snake.svg)

</div>
