<div align="center">
  <img src="./assets/profile-banner.svg" alt="Jeet Soni — AI and intelligent systems profile banner" width="100%" />
</div>

<p align="center">
  <a href="https://github.com/JS-code7"><img src="https://img.shields.io/badge/GitHub-JS--code7-181717?logo=github" alt="GitHub profile" /></a>
  <a href="https://www.linkedin.com/in/jeet-soni-01bb09337/"><img src="https://img.shields.io/badge/LinkedIn-Jeet%20Soni-0A66C2?logo=linkedin&logoColor=white" alt="LinkedIn profile" /></a>
  <a href="mailto:sonijeet669@outlook.com"><img src="https://img.shields.io/badge/Email-Contact-0A66C2?logo=microsoftoutlook&logoColor=white" alt="Email Jeet Soni" /></a>
</p>

# Jeet Soni

**AI / ML Builder • Software Engineer • Intelligent Systems**

Building evidence-driven software across **Generative AI, RAG, intelligent search, automation, cybersecurity, and product engineering**.

I focus on projects where the interesting part is not just the model or UI, but the **system around it**: retrieval, routing, validation, data flow, APIs, security, observability, and reproducible development.

> Profile principle: **show the engineering, not the hype.**

---

## About

My work sits at the intersection of AI-enabled software, application engineering, and security-oriented systems. Current public repositories include a voice-first RAG architecture, a local voice AI assistant, a UPI scam-scanning product, a full-stack portfolio application, and a smart transport operations platform. Some projects are implementation-focused while others are explicitly architecture/MVP work; the profile labels them accordingly rather than treating design documents as shipped systems.

---

## What I Build

| Area | Evidence in this profile |
|---|---|
| 🤖 AI Applications | Local voice assistant using Ollama + Qwen |
| 🔎 RAG & Search | Grounded Voice RAG architecture with hybrid retrieval, reranking and grounding checks |
| 🛡️ Security Products | UPI scam detection / verification workflow |
| 🧩 Full-Stack Systems | React + Express + MongoDB portfolio with API and analytics layers |
| 🚛 Product Engineering | Transport operations platform with fleet, trips, maintenance and analytics modules |
| 🎛️ Interactive Interfaces | Mission-control style portfolio experience with HTML/CSS/JavaScript |

---

## Engineering Stack

### Languages

`Python` `TypeScript` `JavaScript` `HTML` `CSS`

### AI / GenAI

`Ollama` `Qwen` `OpenAI` `Embeddings` `RAG` `Hybrid Retrieval` `Reranking`

### Search & Data

`Elasticsearch` `Redis` `MongoDB` `Mongoose`

### Backend & APIs

`FastAPI` `Express` `REST APIs` `Nodemailer`

### Frontend

`Next.js` `React` `Vite` `Tailwind CSS` `Radix UI`

### Infrastructure & Delivery

`Docker` `Firebase Hosting` `GitHub Actions`

### Security / Reliability Themes

`Grounding & refusal` `Input validation` `RBAC concepts` `Security-focused product workflows`

---

## Featured Projects

### 01 — Grounded Voice RAG
**Repository:** [`hacker_goa_rag`](https://github.com/JS-code7/hacker_goa_rag)  
**Status:** **Architecture + implementation specification**

Voice-first RAG design built around a routing principle: use the cheapest reliable path that can answer correctly. The documented pipeline combines voice input, query normalization, hybrid retrieval, RRF fusion, reranking, evidence validation, adaptive answering, grounding checks, and explicit refusal behavior.

**Technologies:** Python, FastAPI, Next.js, TypeScript, Elasticsearch, Jina AI, Redis, OpenAI, ElevenLabs, Docker.

> The repository itself states that its current state is architecture + implementation specification; this profile does not present it as a completed production pipeline.

<details>
<summary>Architecture</summary>

```mermaid
flowchart LR
    U[User Voice] --> FE[Next.js UI]
    FE --> STT[Speech-to-Text]
    STT --> API[FastAPI Orchestrator]
    API --> Q[Query Router]
    Q --> BM25[BM25]
    Q --> VEC[Vector Search]
    BM25 --> F[RRF Fusion]
    VEC --> F
    F --> RR[Reranker]
    RR --> EV[Evidence Validator]
    EV -->|insufficient| REF[Refusal]
    EV -->|sufficient| AR[Answer Router]
    AR --> EXT[Extractive Path]
    AR --> LLM[Grounded LLM Path]
    EXT --> G[Grounding Check]
    LLM --> G
    G --> TTS[Text-to-Speech]
    TTS --> FE
```

</details>

---

### 02 — Portfolio Platform
**Repository:** [`Portfolio`](https://github.com/JS-code7/Portfolio)  
**Status:** **Full-stack application**

A portfolio system backed by real application infrastructure rather than a static page: React/Vite frontend, Express API layer, MongoDB via Mongoose, contact delivery with Nodemailer, activity logging, analytics aggregation, and an admin summary endpoint.

**Technologies:** Vite, React, Express, MongoDB, Mongoose, Nodemailer, REST APIs.

---

### 03 — ScamGuard UPI
**Repository:** [`UPI_SCAM_DETECTION_1`](https://github.com/JS-code7/UPI_SCAM_DETECTION_1)  
**Status:** **Implemented product repository**

A UPI verification product that lets users scan a UPI ID and surface suspicious entries, with administrative tools for whitelist management. The repository documents a Next.js/React frontend and Firebase hosting/functions setup.

**Technologies:** Next.js 15, React 18, Tailwind CSS, Radix UI, Firebase.

---

### 04 — Jarvis Local AI Assistant
**Repository:** [`Jarvis-_AI_-Assit`](https://github.com/JS-code7/Jarvis-_AI_-Assit)  
**Status:** **Implemented local assistant**

A local, voice-activated assistant designed to work without cloud APIs. It supports wake-word activation, system commands, local LLM responses through Ollama/Qwen, and a chess mode.

**Technologies:** Python, Ollama, Qwen 0.5B, speech input, PyGame.

---

### 05 — TransitOps
**Repository:** [`TransitOps_Smart_Transport_Operations_Platform`](https://github.com/JS-code7/TransitOps_Smart_Transport_Operations_Platform)  
**Status:** **Frontend + architecture; backend planned**

A transport operations platform centered on fleet, driver, trip, maintenance, fuel, expense, and analytics workflows. The repository documents a Django/MySQL backend as planned rather than shipped, so the profile keeps the distinction visible.

**Technologies:** HTML5, CSS3, Bootstrap 5, JavaScript, Chart.js; Django/MySQL planned.

---

## How I Think About Systems

```mermaid
flowchart TD
    A[Problem] --> B[System Boundary]
    B --> C[Data / Retrieval]
    C --> D[Decision or Routing]
    D --> E[Execution]
    E --> F[Validation]
    F --> G[Observability]
    G --> H[User-facing Outcome]
    H --> I[Feedback / Iteration]
    I --> B
```

I prefer architectures where the critical path is visible: what enters the system, what evidence it uses, what decisions are made, how failures are handled, and how the result can be verified.

---

## Engineering Evidence

The profile intentionally distinguishes three kinds of evidence:

- **Implemented:** the public repository documents a working application or assistant.
- **Architecture / MVP:** the repository documents a detailed design/specification but does not claim full implementation.
- **Planned:** the repository explicitly labels a backend, deployment target, or capability as future work.

This keeps the profile technically credible while still showing breadth.

---

## GitHub Snapshot

![GitHub repository snapshot](./generated/github-stats.svg)

The snapshot is generated from GitHub's public repository metadata. It is deliberately secondary to the project evidence above.

---

## Open to

- AI / ML engineering
- Generative AI and RAG systems
- Intelligent search and retrieval workflows
- Software / product engineering
- Security-oriented engineering
- Open-source collaboration

> For current availability, role preferences, and active initiatives: **[NEEDS INPUT]**

---

## Connect

- **GitHub:** [JS-code7](https://github.com/JS-code7)
- **LinkedIn:** [Jeet Soni](https://www.linkedin.com/in/jeet-soni-01bb09337/)
- **Email:** [sonijeet669@outlook.com](mailto:sonijeet669@outlook.com)
- **Portfolio repository:** [`Portfolio`](https://github.com/JS-code7/Portfolio)

---

## Profile System

This repository is itself maintainable: the profile, generated assets, validator, and GitHub Actions workflows are separated so updates can be made without rewriting the entire README.

- [`docs/PROFILE_STRATEGY.md`](./docs/PROFILE_STRATEGY.md) — positioning and information architecture
- [`docs/PROJECT_MATRIX.md`](./docs/PROJECT_MATRIX.md) — evidence-backed project ranking
- [`scripts/validate_profile.py`](./scripts/validate_profile.py) — local/CI validation
- [`scripts/generate_assets.py`](./scripts/generate_assets.py) — deterministic SVG generation
- [`scripts/update_profile.py`](./scripts/update_profile.py) — GitHub metadata snapshot refresh

---

<sub>Built for GitHub-native readability: standard Markdown, Mermaid, lightweight SVGs, restrained badges, and no fabricated metrics.</sub>
