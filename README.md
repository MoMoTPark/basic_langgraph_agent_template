### Basic LangGraph Agent Template

Prototyping template for local LLM deployment with Ollama or other services.

#### Agent workflow

![agent graph](assets/agent_arch.png)

#### Tools

- Web search
- Web scraping with browser impersonation for content retrieval from URLs
- PDF ingestion
- docx ingestion
- RAG (coming soon!)

**Requirements:**

- Python >=3.12
- [uv](https://docs.astral.sh/uv/)

**Quick start:**

1. Install requirements
2. Clone repository and execute `uv sync`
3. Adjust `ChatOllama` parameters in `src/app/graphs/chat_agent.py` to reflect local models or utilise other services for model inference.
4. Tinker `app/main.py` to get started!

**TODO**

- [ ] Memory with session management
- [ ] CLI
- [ ] Streaming output