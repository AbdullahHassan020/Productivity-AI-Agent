# 🤖 Productivity AI Agent

An AI-powered productivity assistant developed as part of the AI Engineering Internship (Week 3).

The application combines Large Language Models (LLMs), LangGraph, Streamlit, and SQLite to help users manage tasks and notes through an intelligent conversational interface with tool calling.

---

# Problem Statement

Managing daily tasks and notes often requires switching between multiple applications. This project demonstrates how an AI agent can automate common productivity workflows by understanding natural language, selecting appropriate tools, executing actions, and maintaining conversational context.

---

# Key Features

- AI-powered task management
- AI-powered notes management
- LangGraph agent workflow
- Tool calling using LangChain Tools
- SQLite database integration
- Session memory
- Execution history
- Dashboard analytics
- Streamlit web interface
- Automated test suite

---

# Architecture Overview

The application follows a modular architecture.

```
User
   │
   ▼
Streamlit Frontend
   │
   ▼
LangGraph Agent
   │
   ├──────────────┐
   ▼              ▼
OpenRouter LLM   Tool Registry
                     │
        ┌────────────┼─────────────┐
        ▼            ▼             ▼
    Task Tools   Note Tools   Planning Tools
                     │
                     ▼
               SQLite Database
                     │
                     ▼
              Execution Logs
```

---

# Tool Catalogue

## Task Tools

- Create Task
- List Tasks
- Complete Task
- Delete Task

## Note Tools

- Create Note
- View Notes

---

# Technology Stack

| Technology | Purpose |
|------------|----------|
| Python | Programming Language |
| Streamlit | User Interface |
| LangGraph | Agent Workflow |
| LangChain | Tool Calling |
| OpenRouter | LLM Provider |
| SQLite | Database |
| Pydantic | Data Validation |

---

# Project Structure

```
Productivity AI Agent
│
├── config
├── database
├── docs
├── logs
├── memory
├── schemas
├── services
├── src
├── tests
├── tools
├── utils
│
├── .env.example
├── main.py
├── requirements.txt
└── README.md
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/<your-username>/Productivity-AI-Agent.git
```

Open the project

```bash
cd Productivity-AI-Agent
```

Create virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file.

Example:

```env
OPENROUTER_API_KEY=your_api_key_here
```

---

# Run the Application

```bash
streamlit run main.py
```

---

# Run Automated Tests

```bash
pytest -v
```

The project includes automated tests for:

- Task creation
- Task listing
- Task completion
- Task deletion
- Pending/completed counts
- Notes creation
- Notes retrieval
- Notes search
- Database initialization
- Database persistence

---

# Example User Requests

Examples:

- Create a high priority task to submit the internship report.
- Show all pending tasks.
- Mark task 2 as completed.
- Delete task 3.
- Save a note about today's meeting.
- Show all notes.

---

# Evaluation Summary

The project was evaluated through multiple experiments covering:

- Tool description quality
- Structured vs unstructured outputs
- Model temperature
- Approval workflow
- Maximum agent steps

A complete evaluation report is available in the `docs` directory.

---

# Documentation

Project documentation includes:

- Architecture Diagram
- Agent Design
- Tool Specifications
- Security Review
- Builder Journal
- Evaluation Report
- Experiment Report

---

# Screenshots

Screenshots are available in the `screenshots` folder.

---
# Known Limitations

- Requires an OpenRouter API key.
- SQLite is intended for local development.
- Human approval workflow can be further enhanced.
- Limited to the currently implemented productivity tools.

---

# Future Improvements

- Calendar integration
- Email assistant
- File management tools
- Multi-user authentication
- Cloud database support
- Deployment to Streamlit Community Cloud or Render

---
