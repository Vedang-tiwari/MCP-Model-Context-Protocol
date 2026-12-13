# ⚡ MCP Autonomous Job Scout, Resume Tailor & Application Agent

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/Model%20Context%20Protocol-FastMCP-8A2BE2?style=for-the-badge" alt="MCP" />
  <img src="https://img.shields.io/badge/Playwright-Stealth-2EAD33?style=for-the-badge&logo=playwright&logoColor=white" alt="Playwright Stealth" />
  <img src="https://img.shields.io/badge/LLM-Gemini%20%7C%20Ollama%20%7C%20Groq-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Gemini and LLMs" />
  <img src="https://img.shields.io/badge/Tests-72%20Passing-success?style=for-the-badge" alt="Tests 72 Passing" />
  <img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License MIT" />
</p>

**Beat the applicant rush without risking your accounts.** Discover fresh tech openings across **30+ job boards & direct ATS portals**, filter out ghost jobs automatically, tailor Word (`.docx`) resumes strictly from your real experience (**zero AI fabrication**), and apply through your **real authenticated Chrome session**.

> **100% Local-First Privacy:** Your personal details, API keys, resumes, SQLite database, and browser sessions stay strictly on your own machine (gitignored by default).

---

## 📑 Table of Contents

- [🎯 What It Does & Why It Exists](#-what-it-does--why-it-exists)
- [✨ Key Features](#-key-features)
- [🏗️ How It Works (Architecture)](#️-how-it-works-architecture)
- [🛠️ Step-by-Step Setup Guide](#️-step-by-step-setup-guide)
  - [Prerequisites](#prerequisites)
  - [Step 1: Clone & Install Dependencies](#step-1-clone--install-dependencies)
  - [Step 2: Configure Your LLM API Key (`.env`)](#step-2-configure-your-llm-api-key-env)
  - [Step 3: Add Your Personal Profile & Resumes](#step-3-add-your-personal-profile--resumes)
- [💻 How to Start & Apply](#-how-to-start--apply)
  - [1. Launch the Web Dashboard (Recommended)](#1-launch-the-web-dashboard-recommended)
  - [2. Connect Your Real Chrome Browser (Stealth CDP Mode)](#2-connect-your-real-chrome-browser-stealth-cdp-mode)
  - [3. Command-Line Interface (CLI) Quick Reference](#3-command-line-interface-cli-quick-reference)
  - [4. 24/7 Autonomous Background Worker](#4-247-autonomous-background-worker)
  - [5. Model Context Protocol (FastMCP) Server](#5-model-context-protocol-fastmcp-server)
- [🤖 Supported LLM Providers](#-supported-llm-providers)
- [📁 Project Layout](#-project-layout)
- [🧪 Running Tests](#-running-tests)
- [❓ Troubleshooting & FAQ](#-troubleshooting--faq)
- [🔒 Security, Privacy & Responsible Use](#-security-privacy--responsible-use)
- [🤝 Contributing](#-contributing)
- [📜 License](#-license)

---

## 🎯 What It Does & Why It Exists

In tech hiring, **applying within the first 24 hours (ideally 2–4 hours)** dramatically increases interview callbacks. Traditional auto-apply scripts fail because:

1. **Bot Bans**: Fresh Selenium/Puppeteer windows trigger Cloudflare, DataDome, and login locks.
2. **Ghost & Expired Jobs**: Candidates waste time on dead links, dummy feeds, and evergreen postings.
3. **Resume Hallucinations**: Generic ChatGPT wrappers invent fake skills or export broken multi-column PDFs that fail ATS parsing.
4. **Dynamic Screening Forms**: Every company ATS (Greenhouse, Lever, Ashby, Workday) asks custom questions that break rigid scripts.

This project solves all four by combining **live multi-source scouting**, **anti-ghosting filters**, **zero-fabrication OpenXML `.docx` tailoring**, **LLM-backed screening question solving**, and **CDP session reuse on your real Chrome browser**.

---

## ✨ Key Features

| Feature | How It Helps You |
|---|---|
| 🌐 **30+ Job Sources & Custom Feeds** | Scans Direct ATS (Greenhouse, Lever, Ashby), LinkedIn, Indeed, Wellfound, RemoteOK, Remotive, Naukri, Hirist, Devfolio, Unstop, Y Combinator, and custom RSS/JSON APIs. |
| 🔥 **24-Hour Freshness Priority** | Automatically puts jobs posted within **≤ 24 hours** at the top of your feed and marks them with `🔥 Fresh` and relative timestamps (`🕒 2h ago`). |
| 🔄 **Unseen Feed Refresh** | Tracks already-viewed jobs per session so clicking **`🔄 Refresh New Jobs`** always surfaces fresh unseen openings rather than repeating the same list. |
| 🛡️ **Ghost Job Detector** | Strips expired requisitions, fake employer seeds, and placeholder URLs both during crawling and during live form inspection (`python cli.py purge-ghosts`). |
| 📄 **Zero-Fabrication Word Resume Tailor** | Generates role-specific `.docx`, `.pdf`, and `.txt` resumes strictly grounded in `config/profile.yaml`, followed by an automated Pass-2 hallucination audit. |
| ✏️ **Interactive In-Browser Resume Editor** | Built-in **Candidate Vault** editor lets you tweak your Objective, Experience bullets, Projects, Skills, and Cover Letter per job before downloading or applying. |
| ⚡ **Real Chrome CDP Session Reuse** | Connects to your open Google Chrome (`--remote-debugging-port=9222`) so applications run in your real logged-in browser without spawning noisy test windows. |
| 🧠 **LLM Screening Solver + HITL Alerts** | Answers application questions from your experience/Q&A bank; pauses with Telegram/Discord alerts if a CAPTCHA, OTP, or `never_auto` field (like SSN or salary expectations) appears. |

---

## 🏗️ How It Works (Architecture)

```mermaid
flowchart TD
    subgraph Discovery ["1. Multi-Platform Discovery"]
        S[30+ Boards, Direct ATS & RSS/JSON Plugins] --> AGG[Deduplication & Scoring]
        AGG --> GHOST{Ghost Job Detector}
        GHOST -->|Valid Listing| DB[(SQLite: data/mcp_jobs.db)]
    end

    subgraph Tailor ["2. Freshness & Zero-Fabrication Tailor"]
        DB --> FRESH[24h Freshness Priority Tiering]
        FRESH --> SCORE[5-Factor Fit Match Scorer]
        SCORE --> TAILOR[Resume Tailor + Audit Agent]
        YAML[(Your Local config/profile.yaml)] --> TAILOR
        TAILOR --> DOCX[Clean ATS .docx via OpenXML]
    end

    subgraph Apply ["3. Real Browser Dispatch"]
        DOCX --> ENGINE[Stealth Dispatcher]
        CHROME[Your Chrome Browser :9222 CDP] --> ENGINE
        ENGINE --> HITL{CAPTCHA / Review?}
        HITL -->|Human Needed| ALERT[Pause + Telegram / Discord Alert]
        HITL -->|Ready| SUBMIT[Attach Custom .docx & Apply]
    end
```

---

## 🛠️ Step-by-Step Setup Guide

### Prerequisites

- **Python 3.10 or higher** ([python.org](https://www.python.org/downloads/))
- **Git**
- **Google Chrome** (used for authenticated CDP session reuse)
- **LLM API Key** — [Google Gemini API](https://aistudio.google.com/apikey) (free tier supported & default) *or* **Ollama** for 100% offline local execution

---

### Step 1: Clone & Install Dependencies

```bash
# 1. Clone the repository
git clone https://github.com/Vedang-tiwari/MCP-Model-Context-Protocol.git
cd MCP-Model-Context-Protocol

# 2. Create a Python virtual environment
python -m venv venv

# 3. Activate the virtual environment
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# Windows (Command Prompt):
.\venv\Scripts\activate.bat
# macOS / Linux:
source venv/bin/activate

# 4. Install Python packages
pip install -r requirements.txt

# 5. Install Playwright browser binaries (used for headless PDF rendering / fallback)
playwright install chromium
```

> **Windows PowerShell note:** If script execution is disabled when running `Activate.ps1`, run:
> `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

---

### Step 2: Configure Your LLM API Key (`.env`)

Create your local `.env` file from the provided template:

```bash
# macOS / Linux / Git Bash:
cp .env.example .env

# Windows PowerShell:
Copy-Item .env.example .env
```

Open `.env` in any text editor and add your **Google Gemini API key** (get one free from [Google AI Studio](https://aistudio.google.com/apikey)):

```ini
# Option A: Google Gemini API (Default & Recommended)
LLM_PROVIDER=gemini
LLM_MODEL=gemini-2.0-flash
GEMINI_API_KEY=your_gemini_api_key_here

# Option B: Groq Cloud (Ultra-fast alternative)
# LLM_PROVIDER=groq
# LLM_MODEL=llama-3.3-70b-versatile
# GROQ_API_KEY=your_groq_api_key_here

# Option C: Ollama (100% Free & Offline Local Models)
# LLM_PROVIDER=ollama
# LLM_MODEL=qwen2.5:14b
# OLLAMA_BASE_URL=http://localhost:11434/v1
```

*(`.env` and all `*api_key*` / `*gemini*key*` patterns are already in `.gitignore` so your keys are never committed.)*

---

### Step 3: Add Your Personal Profile & Resumes

On first run, the app **automatically initializes** starter local config files from the tracked `.example` templates (all personal files are gitignored):

| Local File (Gitignored — Stays Private) | Initialized From | Purpose |
|---|---|---|
| `config/profile.yaml` | `config/profile.example.yaml` | **Master ground truth** for zero-hallucination resume tailoring (identity, experience, projects, education, skills, certifications). |
| `config/candidate_profile.json` | `config/candidate_profile.example.json` | Form-filling credentials, standard Q&A answers, work authorization, and role-resume mappings. |
| `config/search_preferences.json` | `config/search_preferences.example.json` | Target job titles, preferred locations, 24h age limit, and match threshold. |
| `data/templates/mcp-resume-template.docx` | `data/templates/mcp-resume-template.example.docx` | Single-column OpenXML Word ATS resume template populated from your `profile.yaml`. |

You can optionally copy them manually right away and edit them with your own details before launching:

```bash
# macOS / Linux / Git Bash:
cp config/profile.example.yaml config/profile.yaml
cp config/candidate_profile.example.json config/candidate_profile.json
cp config/search_preferences.example.json config/search_preferences.json
```

**Customizing Your Resume:**
1. Open **`config/profile.yaml`** and replace the example `Alex Mercer` placeholder data with your real name, email, phone, GitHub/LinkedIn links, education, work experience, projects, and skills.
2. Place your base PDF resume at `config/resume.pdf`, or upload role-specific resumes (e.g., AI Engineer, SWE, Backend) directly inside the **Candidate Vault** tab of the Web Dashboard!
3. If you open **`data/templates/mcp-resume-template.docx`** in Microsoft Word or LibreOffice Writer, you can tweak typography/colors while keeping the single-column section order (`OBJECTIVE`, `EDUCATION`, `EXPERIENCE`, `PROJECTS`, `SKILL SUMMARY`, `CERTIFICATIONS`). When generating resumes, the renderer updates your name, contact info, hyperlinks, objective, bullets, and skills dynamically from `config/profile.yaml`.

---

## 💻 How to Start & Apply

### 1. Launch the Web Dashboard (Recommended)

Start the local dashboard server:

```bash
python cli.py web --port 8000
```

Open **[http://localhost:8000](http://localhost:8000)** in your browser.

```
┌────────────────────────────────────────────────────────────────────────┐
│  ⚡ MCP Job Scout & Application Dashboard                              │
├────────────────────────────────────────────────────────────────────────┤
│  [Jobs Feed]  [Scout Engine]  [Candidate Vault]  [Platforms]  [System] │
│                                                                        │
│  [Total: 1,420]  [🔥 Fresh <=24H: 48]  [Qualified >=70%: 312]           │
│                                                                        │
│  [🔄 Refresh New Jobs]  [⚡ Live Sweep & Refresh]  [🧹 Clean Ghosts]   │
│                                                                        │
│  94%  Senior AI Engineer · Stripe · Remote [🔥 Fresh (2h ago)]         │
│       [Open ↗]  [Details]  [✏️ Edit Resume]  [📄 Tailor]  [⚡ Auto-Apply]│
└────────────────────────────────────────────────────────────────────────┘
```

**Recommended First Workflow in the UI:**
1. Go to **Candidate Vault** → fill in or verify your profile details, upload any role-specific resumes, and preview your Word ATS template.
2. Go to **Scout Engine** → choose your target role keywords (e.g., `AI Engineer`, `Python Developer`), pick **All Platforms** or a specific board, and click **`⚡ Trigger Live Sweep`**.
3. Switch to **Jobs Feed** → fresh openings posted in the last **24 hours** appear first!
   - Click **`🔄 Refresh New Jobs`** to page through unseen openings without repeats.
   - Click **`✏️ Edit Resume`** on any job to tailor bullets & cover letter interactively and download/attach the `.docx`.
   - Start safely in **Review Mode** (`Pre-fill (Review Mode)`) so the agent fills forms in your browser and pauses for you to inspect before clicking Submit!

---

### 2. Connect Your Real Chrome Browser (Stealth CDP Mode)

To apply on logged-in sites (LinkedIn, Indeed, Greenhouse, Wellfound) inside your **real Chrome browser tabs** without bot detection:

1. **Close all currently running Chrome windows**, then launch Chrome with remote debugging enabled:

   - **Windows (`launch_chrome.bat` or PowerShell):**
     ```powershell
     python cli.py chrome --port 9222
     ```
     *Or manually:*
     ```powershell
     chrome.exe --remote-debugging-port=9222 --user-data-dir="data/browser_profile"
     ```
   - **macOS:**
     ```bash
     /Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --remote-debugging-port=9222 --user-data-dir="data/browser_profile"
     ```
   - **Linux:**
     ```bash
     google-chrome --remote-debugging-port=9222 --user-data-dir="data/browser_profile"
     ```

2. **Sign in once** inside that Chrome window to LinkedIn, Indeed, Wellfound, etc. Cookies stay locally inside `data/browser_profile` (gitignored).
3. Whenever you trigger **Apply**, the agent attaches to your open Chrome instance over `http://127.0.0.1:9222` and works right in your existing session.

---

### 3. Command-Line Interface (CLI) Quick Reference

```bash
# Discover fresh jobs across all enabled platforms (last 24h)
python cli.py scout

# Discover jobs on a single platform (e.g. ats_direct, sprout, hirist, wellfound)
python cli.py scout --platform ats_direct

# Override roles for one sweep
python cli.py scout -r "AI Engineer" -r "Backend Engineer" --age 12

# View top matching discovered jobs (24h fresh first)
python cli.py list --limit 25 --min-score 70

# Clean expired or ghosted postings from the local SQLite database
python cli.py purge-ghosts

# Score fit for a specific job ID
python cli.py evaluate <job_id>

# Generate a zero-fabrication tailored Word (.docx) & text resume for a job
python cli.py tailor <job_id>

# Pre-fill an application in Review Mode (recommended first)
python cli.py apply <job_id>

# Fully automated apply (only after verifying review mode works for your profile)
python cli.py apply <job_id> --auto-submit

# Manage custom job boards / RSS / JSON API sources
python cli.py platform list
python cli.py platform add --name "remoteok" --type "rss" --url "https://remoteok.com/remote-jobs.rss"
python cli.py platform toggle indeed --disable

# Check application metrics & statistics
python cli.py stats
```

---

### 4. 24/7 Autonomous Background Worker

Run continuous polling, scoring, and optional auto-application in the background:

```bash
python cli.py worker
```

---

### 5. Model Context Protocol (FastMCP) Server

Expose your job agent as native MCP tools inside **Claude Desktop**, **Cursor**, or **Antigravity IDE**:

Add this to your MCP client config (e.g., `claude_desktop_config.json`), replacing the `cwd` path with your local clone directory:

```json
{
  "mcpServers": {
    "job-agent": {
      "command": "python",
      "args": ["-m", "mcp_server.server"],
      "cwd": "/path/to/MCP-Model-Context-Protocol"
    }
  }
}
```

#### Available MCP Tools
- `search_recent_jobs(roles, platform, min_match_score, trigger_live_crawl)`
- `evaluate_job_fit(job_id)`
- `tailor_resume_for_job(job_id)`
- `apply_to_job(job_id, auto_submit)`
- `get_application_status()`
- `get_candidate_profile()`
- `purge_ghost_jobs()`

---

## 🤖 Supported LLM Providers

The LLM client uses an OpenAI-compatible chat/tool-calling interface, so you can swap providers in `.env` with zero code changes:

| Provider | Default / Recommended Model | Type | Cost | Notes |
|---|---|---|---|---|
| **Google Gemini (Default)** | `gemini-2.0-flash` / `gemini-1.5-flash` | Cloud | Free Tier Available | Uses Gemini's official OpenAI-compatible endpoint with 1M context & fast tool calling. |
| **Ollama** | `qwen2.5:14b` / `llama3.3:70b` | Local | 100% Free / Offline | Runs entirely on your own GPU/CPU with zero API keys. |
| **Groq** | `llama-3.3-70b-versatile` / `qwen-2.5-32b` | Cloud | Free Tier Available | Ultra-high token throughput for fast Q&A generation. |
| **DeepSeek / OpenAI / Anthropic** | `deepseek-chat`, `gpt-4o`, `claude-3-5-sonnet` | Cloud | Pay-as-you-go | Optional drop-in configurations via `.env`. |

---

## 📁 Project Layout

```text
MCP-Model-Context-Protocol/
├── applicator/                    # Browser automation, form filling & alerts
│   ├── adapters/                  # Strategy adapters (ATS API, browser, email, redirect)
│   ├── browser.py                 # Playwright CDP session manager (reuses real Chrome)
│   ├── form_filler.py             # ATS form filler & dead-listing detector
│   ├── hitl.py                    # Human-in-the-loop Telegram/Discord alerting
│   └── screening_solver.py        # Grounded LLM screening Q&A solver
├── config/
│   ├── candidate_profile.example.json
│   ├── companies.yaml             # Curated Greenhouse / Lever / Ashby board tokens
│   ├── custom_platforms.json      # Dynamic RSS/JSON board definitions
│   ├── profile.example.yaml       # Starter YAML profile template
│   ├── qa_bank.yaml               # Confidence-rated reusable answers & never_auto rules
│   └── search_preferences.example.json
├── core/
│   ├── config.py                  # Environment & settings loader
│   ├── database.py                # SQLite job store with unseen pagination & purge
│   ├── ghost_job_detector.py      # Anti-ghosting & stale-posting filters
│   ├── guardrails.py              # Scam detection, PII guardrails & domain allowlists
│   ├── llm_client.py              # Unified Gemini / Ollama / Groq / OpenAI-compatible client
│   ├── models.py                  # Pydantic data schemas
│   ├── orchestrator.py            # Natural-language tool-calling agent
│   ├── profile_manager.py         # Profile auto-init, fit evaluation & multi-resume routing
│   ├── resume_docx_renderer.py    # Standard-library OpenXML Word (.docx) generator
│   ├── resume_tailor_agent.py     # Zero-fabrication resume tailoring & Pass-2 audit
│   └── scoring.py                 # 5-factor semantic scorer & 24h freshness engine
├── data/
│   └── templates/
│       └── mcp-resume-template.example.docx   # Clean ATS single-column Word template
├── discovery/
│   ├── aggregator.py              # Concurrent multi-platform crawl & deduplicator
│   ├── base.py                    # Provider base interface
│   ├── plugins/                   # Drop-in custom provider scripts
│   ├── providers/                 # 30+ job platform scrapers & API connectors
│   └── registry.py                # Platform enable/disable & custom registry
├── mcp_server/
│   └── server.py                  # FastMCP server exposing tools to AI IDEs
├── web/
│   ├── server.py                  # Starlette/Uvicorn REST API & SPA server
│   └── static/                    # Dark-mode web dashboard (HTML, CSS, Vanilla JS)
├── tests/                         # Automated unit & API test suite
├── .env.example                   # Environment variable template
├── .gitignore                     # Protects .env, API keys, profiles, resumes, DBs
├── cli.py                         # Main CLI entry point
├── launch_chrome.bat              # Windows helper to launch Chrome with CDP port 9222
├── requirements.txt
└── README.md
```

---

## 🧪 Running Tests

Run the full automated unit & API test suite after setup:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

Run individual test modules:

```bash
python -m unittest tests/test_freshness_priority.py -v
python -m unittest tests/test_ghost_job_detector.py -v
python -m unittest tests/test_resume_template_and_editor.py -v
python -m unittest tests/test_resume_tailor_agent.py -v
python -m unittest tests/test_refresh_unseen_jobs.py -v
```

---

## ❓ Troubleshooting & FAQ

- **Why isn't the agent connecting to my open Chrome browser?**
  Chrome only exposes `--remote-debugging-port=9222` if **all existing Chrome processes are closed first** before launching with `--remote-debugging-port=9222` (or running `python cli.py chrome --port 9222`). Check if `http://127.0.0.1:9222/json/version` responds in your browser.
- **What happens if I don't set `GEMINI_API_KEY`?**
  Job discovery, deterministic scoring, ghost detection, Web UI browsing, template `.docx` rendering, and rule-based resume tailoring all still work offline. Set `GEMINI_API_KEY` (or run Ollama locally) to enable LLM screening Q&A solving and conversational agent workflows.
- **How do I ensure my personal resume and API keys are never pushed to GitHub?**
  `.gitignore` ignores `.env`, `*api_key*`, `*gemini*key*`, `*.pdf`, `*.docx` (except `mcp-resume-template.example.docx`), `config/profile.yaml`, `config/candidate_profile.json`, `config/search_preferences.json`, `data/*.db`, and `data/browser_profile/`. Always double-check `git status` before pushing forks or contributions.

---

## 🔒 Security, Privacy & Responsible Use

1. **Always Test in Review Mode First**: Keep `"auto_apply": false` in `config/search_preferences.json` until you have reviewed pre-filled applications for your profile.
2. **Zero-Hallucination Audits**: `ResumeTailorAgent` compares every generated summary, skill, institution, and employer against `config/profile.yaml` and flags any fabricated claim as an audit violation.
3. **Built-in Guardrails**: Includes scam/fee phrase blocking (`FEE_OR_FINANCIAL_REQUEST`), sensitive government ID stops (`SENSITIVE_GOV_ID`), prompt-injection sanitization on untrusted job descriptions, and strict domain safety checks.

---

## 🤝 Contributing

Contributions, new job board providers, bug fixes, and documentation improvements are very welcome!

1. Fork [Vedang-tiwari/MCP-Model-Context-Protocol](https://github.com/Vedang-tiwari/MCP-Model-Context-Protocol)
2. Clone your fork & create a feature branch:
   ```bash
   git clone https://github.com/Vedang-tiwari/MCP-Model-Context-Protocol.git
   cd MCP-Model-Context-Protocol
   git checkout -b feature/your-feature-name
   ```
3. Run tests to make sure everything passes:
   ```bash
   python -m unittest discover -s tests -p "test_*.py"
   ```
4. Commit cleanly (never commit `.env`, personal profiles, or `.db` files) and open a Pull Request.

---

## 📜 License

Released under the **MIT License**. Free for personal and open-source use.
