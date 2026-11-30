# Eli (Elijah) — Eli-Mira

**CS student at Culture & Science City, Egypt.** Building production-grade systems: medical ERP, AI routing infrastructure, gesture control, and desktop POS. Arabic/English RTL. Zero-cost stack where it counts.

---

## Top 4 Projects

### 1. Medical Company System (erp-medical-dms)
**Egyptian medical-distribution ERP-lite** — FastAPI + PostgreSQL + Vanilla JS PWA. Replaces 7 Arabic Excel workbooks for ElsebaeyPharma.

- **Real invoices, stock, AR ledger** — posting gate closed in demo (`POSTING_ENABLED=false`)
- **Arabic/English RTL**, palette search (⌘K), PWA installable, Lighthouse 100/100/100
- **Architecture diagram** → [Interactive HTML](https://github.com/Eli-Mira/erp-medical-dms/blob/integration/erp-i1-20261026/docs/architecture.html)
- **Screenshots** → [Desktop](https://github.com/Eli-Mira/erp-medical-dms/tree/integration/erp-i1-20261026/docs/evidence/invoice-cycle/browser_test_20261019) | [Mobile](https://github.com/Eli-Mira/erp-medical-dms/tree/integration/erp-i1-20261026/docs/evidence/invoice-cycle/browser_test_20261019) | [Workflow](https://github.com/Eli-Mira/erp-medical-dms/tree/integration/erp-i1-20261026/docs/evidence/invoice-cycle/browser_test_20261019)
- **Verification** → `python verify_invoice_cycle.py` (disposable DB, asserts stock/AR invariants)
- **Release** → [v1.1.0](https://github.com/Eli-Mira/erp-medical-dms/releases/tag/v1.1.0)

`FastAPI` `PostgreSQL 16` `Vanilla JS PWA` `Docker` `Alembic` `RBAC`

---

### 2. HarnessXGate
**Zero-dependency multi-engine free AI router** — Auto-failover across 16+ providers, live web dashboard, MCP server, one-command installer.

- **Fallback chain**: OpenCode → Copilot → FreeLLMAPI → DeepAI (blocked by design, GUI-only)
- **MCP server** — exposes `fleet_health`, `fleet_ask`, `fleet_sessions` tools
- **Web dashboard** — real-time provider status, latency, token costs
- **Docker-first** — `docker compose up` and it runs
- **Release** → [v1.0.0](https://github.com/Eli-Mira/HarnessXGate/releases/tag/v1.0.0)

`Python 3.14` `FastAPI` `MCP` `Docker` `FreeLLMAPI` `OpenCode` `Copilot`

---

### 3. Gesture Control
**Hand-tracking desktop control** — MediaPipe + OpenCV. Control your OS with gestures: click, scroll, drag, virtual keyboard.

- **MediaPipe Hands** — 21 landmarks, 30 FPS on CPU
- **Gesture map** — pinch=click, spread=scroll, fist=drag, peace=right-click
- **Virtual keyboard** — gesture-typed text input
- **Calibration UI** — per-user sensitivity tuning
- **Release** → [v1.0.0](https://github.com/Eli-Mira/gesture-control/releases/tag/v1.0.0)

`Python` `MediaPipe` `OpenCV` `PyAutoGUI` `Tkinter` `NumPy`

---

### 4. Hearth POS
**Restaurant POS system** — PySide6 desktop app. Offline-first, multi-terminal, kitchen display, Arabic/English.

- **Offline-first** — SQLite local, syncs when online
- **Kitchen display** — real-time order tickets, bump screen
- **Multi-terminal** — tables, splits, discounts, voids
- **Reports** — Z-report, X-report, product mix, staff sales
- **Release** → [v1.0.0](https://github.com/Eli-Mira/hearth-pos/releases/tag/v1.0.0)

`Python` `PySide6` `SQLite` `PostgreSQL` `ReportLab` `ZeroMQ`

---

## Other Projects

| Project | Description | Stack |
|---------|-------------|-------|
| [DevSquad](https://github.com/Eli-Mira/dev-squad) | Multi-agent code review system (LangGraph) | Python, LangGraph, FastAPI |
| [Fruit Slicer](https://github.com/Eli-Mira/fruit-slicer) | Arcade game (pygame) | Python, pygame |
| [UpgradeAtlas](https://github.com/Eli-Mira/upgradeatlas) | College project — Laravel 13 + React + PostgreSQL 16 | PHP, React, PostgreSQL |
| [EliLain-Intel](https://github.com/Eli-Mira/EliLain-Intel-Public) | AI/tool intelligence dashboard (sanitized) | Python, FastAPI, React |
| [Free API Tracker](https://github.com/Eli-Mira/free-api-tracker) | Self-updating tracker for free-tier LLM APIs | Python, GitHub Actions |

---

## Learning Path

`CS50P` → `CS50 SQL` → **Data Engineering** → **AI/ML Engineering** → Financial independence through code.

Current: Data Engineering (Python, SQL, PostgreSQL, Docker, CI/CD)

---

## Tech Stack

**Core:** Python 3.14, SQL, PostgreSQL 16, Docker, Git  
**Desktop:** PySide6, Tkinter, PyAutoGUI  
**AI/ML:** MediaPipe, OpenCV, FreeLLMAPI, MCP, OpenCode  
**Web:** FastAPI, Vanilla JS PWA, React (learning)  
**Infra:** GitHub Actions, Docker Compose, Alembic, Ruff, pytest

---

## GitHub Stats

![EliMira's Stats](https://github-readme-stats.vercel.app/api?username=Eli-Mira&show_icons=true&theme=tokyonight&hide_border=true)
![Top Langs](https://github-readme-stats.vercel.app/api/top-langs/?username=Eli-Mira&layout=compact&theme=tokyonight&hide_border=true)

---

## Connect

- **GitHub** → [github.com/Eli-Mira](https://github.com/Eli-Mira)
- **LinkedIn** → [linkedin.com/in/eli-mira](https://linkedin.com/in/eli-mira)
- **Portfolio** → [eli-mira.github.io](https://eli-mira.github.io)
- **Email** → emadgamer252@gmail.com

---

*Egypt (UTC+3) • Built on Mira (ASUS TUF A16) • CS @ Culture & Science City*
