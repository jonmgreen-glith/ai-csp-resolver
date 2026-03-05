# AI CSP Resolver (POC)

Proof-of-concept tool that detects Content Security Policy violations and generates AI-assisted code fixes.

## Architecture

React frontend  
FastAPI backend  
LLM providers (OpenAI / Ollama)

Workflow:

1. Trigger CSP violation
2. Violation logged by backend
3. Violations dashboard shows issue
4. LLM generates remediation
5. Human reviews diff
6. Pull request generated

## Setup

### Backend

cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

Start server:

uvicorn backend.main:app --reload

### Frontend

cd frontend
npm install
npm start

Frontend runs at:
http://localhost:3000

Backend runs at:
http://localhost:8000