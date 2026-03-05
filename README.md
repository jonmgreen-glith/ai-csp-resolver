# AI CSP Resolver (Proof of Concept)

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![React](https://img.shields.io/badge/React-Frontend-61DAFB)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![LLM](https://img.shields.io/badge/LLM-OpenAI%20%7C%20Ollama-purple)
![Status](https://img.shields.io/badge/status-POC-orange)
![License](https://img.shields.io/badge/license-MIT-green)
![GitHub stars](https://img.shields.io/github/stars/YOUR_USERNAME/ai-csp-resolver)

AI CSP Resolver is a proof-of-concept security engineering tool that detects **Content Security Policy (CSP) violations** and generates **AI-assisted code fixes** with a human-in-the-loop review workflow.

The goal of this project is to demonstrate how LLMs can assist developers in **identifying and remediating security issues directly within the development workflow**.

---

## Overview

Modern applications often generate CSP violations due to insecure patterns such as:

* `eval()` usage
* inline scripts
* unsafe external sources

This tool demonstrates a pipeline where:

1. A CSP violation occurs in a React application
2. The violation is reported to a FastAPI backend
3. An LLM analyzes the issue and proposes a fix
4. The developer reviews the diff in a dashboard
5. A pull request (or local patch) can be generated

---

## Demo

<h2 align="center">Dashboard</h2>

<p align="center">
  <img src="docs/dashboardupper.png" width="45%">
  <img src="docs/dashboardlower.png" width="45%">
</p>

Left: CSP violations dashboard
Right: AI-generated remediation with diff viewer

---

## Architecture

```
React Frontend
      │
      ▼
CSP Violation Event
      │
      ▼
FastAPI Backend
      │
      ├── Violation Logging
      ├── Repository File Reader
      ├── LLM Provider Abstraction
      │
      ▼
AI Fix Generation
      │
      ▼
Human Review Dashboard
      │
      ▼
Pull Request / Patch Creation
```

---

## Project Structure

```
aiCSPResolver/
│
├ backend/
│   ├ api/          # FastAPI routes
│   ├ llm/          # LLM provider abstraction
│   ├ services/     # LLM + git services
│   ├ utils/        # repo utilities
│   └ main.py
│
├ frontend/
│   ├ public/
│   └ src/
│       ├ pages/
│       │   ├ Violations.js
│       │   └ ViolationOne.js
│       ├ api.js
│       └ App.js
│
├ docs/             # screenshots
├ .env.example
└ README.md
```

---

## LLM Provider Support

The backend supports pluggable LLM providers.

Currently implemented:

* **OpenAI**
* **Ollama (local models)**

Additional providers (Anthropic, HuggingFace, etc.) can be added easily through the provider interface.

---

## Setup

### 1. Clone Repository

```
git clone https://github.com/YOUR_USERNAME/ai-csp-resolver.git
cd ai-csp-resolver
```

---

### 2. Configure Environment

Create a `.env` file using the template:

```
cp .env.example .env
```

Example:

```
OPENAI_API_KEY=your_key_here
LLM_PROVIDER=openai
```

---

### 3. Backend Setup

```
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Run backend:

```
uvicorn backend.main:app --reload
```

Backend will run at:

```
http://localhost:8000
```

---

### 4. Frontend Setup

```
cd frontend
npm install
npm start
```

Frontend will run at:

```
http://localhost:3000
```

---

## Demo Workflow

1. Navigate to the violation test page
2. Trigger a CSP violation
3. The violation appears in the dashboard
4. Click **Resolve**
5. AI generates a proposed fix
6. Review the diff
7. Create a pull request / patch

---

## Purpose

This project demonstrates how AI tooling can support **secure development workflows** by:

* surfacing security issues automatically
* proposing code fixes
* keeping developers in control through human review

---

## Future Improvements

Possible next steps:

* automatic source file mapping from CSP stack traces
* GitHub API integration for real pull requests
* structured JSON validation for LLM responses
* evaluation across multiple LLM providers
* repository-aware code search

---

## License

MIT License
