# 📝 Blog Generation Agent using LangGraph & FastAPI

An AI-powered Blog Generation application built using **LangGraph**, **LangChain**, **Groq LLM**, and **FastAPI**. The application generates SEO-friendly blogs from a given topic and can translate the generated content into multiple languages such as **Hindi** and **French** using an intelligent LangGraph workflow.

---

## 🚀 Features

- ✨ Generate SEO-friendly blog titles
- 📝 Generate detailed blog content
- 🌐 Translate blogs into:
  - Hindi
  - French
- 🔀 LangGraph conditional routing for language selection
- ⚡ FastAPI REST API
- 🤖 Powered by Groq Llama 3.1 8B Instant Model
- 📄 Markdown formatted output

---

# Tech Stack

- Python
- FastAPI
- LangChain
- LangGraph
- Groq LLM
- Pydantic
- Uvicorn

---

# Project Structure

```
BLOG_GENERATION/
│
├── app.py                     # FastAPI Application
├── main.py
├── requirements.txt
├── langgraph.json
├── request.json
│
├── src/
│   ├── graphs/
│   │      graph_builder.py    # Builds LangGraph workflow
│   │
│   ├── llms/
│   │      groqllm.py          # Groq LLM configuration
│   │
│   ├── nodes/
│   │      blog_node.py        # Blog generation & translation nodes
│   │
│   └── states/
│          blogstate.py        # LangGraph State definitions
│
└── README.md
```

---

# LangGraph Workflow

## Topic Generation Flow

```
START
   │
   ▼
Title Creation
   │
   ▼
Content Generation
   │
   ▼
END
```

---

## Translation Flow

```
START
   │
   ▼
Title Creation
   │
   ▼
Content Generation
   │
   ▼
Language Router
      │
      ├────────► Hindi Translation
      │                 │
      │                 ▼
      │                END
      │
      └────────► French Translation
                        │
                        ▼
                       END
```

The router automatically decides which translation node should execute based on the language provided in the request.

---

# Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/blog-generation-agent.git

cd blog-generation-agent
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file.

```env
GROQ_API_KEY=your_groq_api_key

LANGCHAIN_API_KEY=your_langsmith_api_key

LANGCHAIN_PROJECT=BlogGeneration
```

---

# Run the Application

```bash
python app.py
```

or

```bash
uvicorn app:app --reload
```

Server runs on

```
http://localhost:8000
```

---

# API Endpoint

## Generate Blog

**POST**

```
/blogs
```

---

## Request (English)

```json
{
    "topic":"Artificial Intelligence"
}
```

---

## Request (Hindi)

```json
{
    "topic":"Artificial Intelligence",
    "language":"Hindi"
}
```

---

## Request (French)

```json
{
    "topic":"Artificial Intelligence",
    "language":"French"
}
```

---

## Sample Response

```json
{
    "data": {
        "blog": {
            "title": "The Future of Artificial Intelligence",
            "content": "..."
        }
    }
}
```

---

# LangGraph Components

## State

The application uses a TypedDict state.

```python
BlogState
├── topic
├── blog
└── current_language
```

---

## Nodes

### Title Creation

- Generates an SEO-friendly blog title.

### Content Generation

- Generates detailed blog content.

### Route Node

- Determines which translation path should execute.

### Hindi Translation

- Converts blog into Hindi.

### French Translation

- Converts blog into French.

---

# LLM

The project uses

```
Groq
```

Model

```
llama-3.1-8b-instant
```

through LangChain's `ChatGroq` interface.

---


