# Lab-6: AI-Assisted Peer Review (Insurance Data Platform)

## Overview
This repository contains the implementation of **Lab-6: AI-Assisted Peer Review**. The goal is to conduct a structured, AI-driven audit of an Insurance Data Platform application.

## Engineering Workflow
1. **Clone Peer Repository**: Clone the target application to be reviewed.
2. **AI Audit Engine**: Use Groq Llama 3.1 8b to analyze code quality, security, and logic.
3. **Checklist Validation**: Verify against Security, Performance, Testing, and Documentation standards.
4. **Review Submission**: Generate structured PR comments and a summary.

## Tech Stack
- **Language**: Python 3.11+
- **LLM**: Llama 3.1 8b (via Groq API)
- **Framework**: Streamlit (Target App)
- **Environment**: Managed Virtual Env

## Structure
- `archive/`: Contains `archive.md` (Engineering Ledger).
- `scripts/`: Python scripts for automated auditing.
- `reviews/`: Generated PR comments and summaries.
