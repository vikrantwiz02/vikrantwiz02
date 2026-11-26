<p align="center">
  <img src="./assets/hero.svg" width="100%" alt="Vikrant Kumar — Full-Stack Software Engineer" />
</p>

<p align="center">
  <a href="https://www.vikrantkumar.site/"><img src="https://img.shields.io/badge/PORTFOLIO-08070D?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio" /></a>
  <a href="https://linkedin.com/in/vikrantwiz02"><img src="https://img.shields.io/badge/LINKEDIN-08070D?style=for-the-badge&logo=linkedin&logoColor=A78BFA" alt="LinkedIn" /></a>
  <a href="mailto:vikrantkrd@gmail.com"><img src="https://img.shields.io/badge/EMAIL-08070D?style=for-the-badge&logo=gmail&logoColor=EC4899" alt="Email" /></a>
  <a href="https://github.com/vikrantwiz02?tab=repositories"><img src="https://img.shields.io/badge/REPOSITORIES-08070D?style=for-the-badge&logo=github&logoColor=FBBF24" alt="Repositories" /></a>
</p>

<p align="center">
  <strong>I turn complex workflows into software that people can rely on.</strong><br />
  <sub>B.Tech CSE at IIITDM Jabalpur · 2023–2027 · C4GT'26 Contributor · Building from interface to infrastructure</sub>
</p>

## AI-agent evaluation

### Grading loop for AI-built modules · Fusion ERP

> **100+ module pull requests from 99 students since it launched on 15 Nov 2026.** Each student builds an ERP module from a written spec with an AI coding agent. This loop decides when a module can merge without rework, and it is built so that neither the agent nor the student can game the score.

- A fresh reviewer agent scores 9 dimensions and re-runs every gate itself: lint, import contracts, coverage floors, pytest and Playwright. Every score must rest on a command it ran that round. [#563](https://github.com/FusionIIIT/Fusion-Integrated/pull/563)
- Mutation check: the reviewer breaks three spec rules the author did not pick and confirms a test fails.
- Anti-gaming rules: changes to CI, test config or the harness, text that addresses the reviewer, and skipped or excluded tests are all Blockers.
- Built a real-stack Playwright harness that found 5 bugs unit and API tests had missed, including an unguarded route in the reference module every agent copies. [#564](https://github.com/FusionIIIT/Fusion-Integrated/pull/564) · [#570](https://github.com/FusionIIIT/Fusion-Integrated/pull/570)
- Pair mode: a second student, on a model from a different provider, writes frozen tests from the spec before the AI sees any code. [#574](https://github.com/FusionIIIT/Fusion-Integrated/pull/574)

## Selected engineering work

<p align="center">
  <a href="https://github.com/vikrantwiz02/KansoState"><img src="./assets/kansostate-card.svg" width="49%" alt="KansoState — real-time meeting intelligence" /></a>
  <a href="https://github.com/vikrantwiz02/GridShift"><img src="./assets/gridshift-card.svg" width="49%" alt="GridShift — renewable-aware workload scheduling" /></a>
</p>

<p align="center">
  <a href="https://github.com/vikrantwiz02/mcp-warden"><img src="./assets/mcp-warden-card.svg" width="49%" alt="mcp-warden — policy-based security middleware" /></a>
  <a href="https://github.com/vikrantwiz02/GitMaintainer"><img src="./assets/gitmaintainer-card.svg" width="49%" alt="GitMaintainer — priority inbox for maintainers" /></a>
</p>

<p align="center">
  <sub>
    Live: <a href="https://kansostate.vikrantkumar.site">KansoState</a> ·
    <a href="https://gridshift.vikrantkumar.site">GridShift</a> ·
    <a href="https://git-maintainer-web.vercel.app">GitMaintainer</a> ·
    Package: <a href="https://www.npmjs.com/package/mcp-warden">mcp-warden</a>
  </sub>
</p>

## Production impact

### Fusion ERP · Full-Stack Developer

> **200+ merged pull requests across four repositories.** I work across React interfaces, Django services, relational models, permissions, tests, and CI for IIIT Jabalpur's institutional platform.

Recent work includes:

- Built a resumable course-allocation workflow across [backend #1967](https://github.com/FusionIIIT/Fusion/pull/1967) and [client #299](https://github.com/FusionIIIT/Fusion-client/pull/299).
- Generalized academic sections across the data model and interface in [backend #1965](https://github.com/FusionIIIT/Fusion/pull/1965) and [client #297](https://github.com/FusionIIIT/Fusion-client/pull/297).
- Reworked student onboarding and corrected admission-data faults in [backend #1959](https://github.com/FusionIIIT/Fusion/pull/1959) and [client #294](https://github.com/FusionIIIT/Fusion-client/pull/294).
- Introduced manifest-driven role policy and grant isolation in [system administrator #90](https://github.com/FusionIIIT/Fusion_System_Administrator/pull/90).

**[Explore my merged Fusion work →](https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3Avikrantwiz02+org%3AFusionIIIT)**

### Medic Community Health Toolkit · C4GT Contributor

> **15 merged pull requests to an external production codebase.** My contributions span product features, permissions, deployment reliability, end-to-end testing, and CI security.

- Added bulk operations and recursive contact-hierarchy deletion in [#11236](https://github.com/medic/cht-core/pull/11236).
- Enabled external dataset selection in forms in [#10971](https://github.com/medic/cht-core/pull/10971).
- Extended the UI-extension surface across navigation in [#10921](https://github.com/medic/cht-core/pull/10921) and [#10785](https://github.com/medic/cht-core/pull/10785).
- Strengthened permissions and CI security in [#10795](https://github.com/medic/cht-core/pull/10795), [#10837](https://github.com/medic/cht-core/pull/10837), and [#10857](https://github.com/medic/cht-core/pull/10857).

**[Explore all merged CHT contributions →](https://github.com/medic/cht-core/pulls?q=is%3Apr+is%3Amerged+author%3Avikrantwiz02)**

## Full-stack, for real

I am most useful when a feature crosses boundaries—when the interface, API contract, data model, permissions, deployment, and tests all need to move together.

| Product engineering | Services | Data & real time | Delivery & quality |
|---|---|---|---|
| React, Next.js, Redux Toolkit, Tailwind CSS | Django, FastAPI, Gin, Node.js | PostgreSQL, Firestore, WebRTC, WebSockets, SSE | Docker, Terraform, GCP, GitHub Actions |
| Accessible interfaces, complex workflows, state management | REST APIs, authentication, authorization, background processing | Schema design, event pipelines, synchronization, optimization | pytest, Vitest, Playwright, k6, CI security |

## Engineering activity

<p align="center">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=vikrantwiz02&bg_color=08070d&color=e7e5f4&line=a78bfa&point=fbbf24&area=true&hide_border=true" width="100%" alt="Vikrant Kumar's GitHub contribution activity" />
</p>

---

<div align="center">

### Let's build something worth shipping.

I'm open to software engineering internships, 2027 graduate opportunities, and serious open-source collaboration.

[![Start a conversation](https://img.shields.io/badge/START_A_CONVERSATION-A78BFA?style=for-the-badge&logo=linkedin&logoColor=08070D)](https://linkedin.com/in/vikrantwiz02)
[![Email me](https://img.shields.io/badge/EMAIL_ME-EC4899?style=for-the-badge&logo=gmail&logoColor=white)](mailto:vikrantkrd@gmail.com)

</div>
