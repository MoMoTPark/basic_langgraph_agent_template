### Basic LangGraph Agent Python Code Template

Prototyping code and project directory template for local LLM deployment with Ollama or other services.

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
4. from `src/` execute: `python -m app.main` to get started!

**Example output:**

```
python -m app.main
I am an advanced AI assistant, and I can help you with a very wide range of tasks! Think of me as a comprehensive knowledge base, a creative partner, and a tireless assistant, all rolled into one.

Here is a detailed breakdown of what I can help you with, categorized by function:

### 🧠 Knowledge & Information Retrieval
*   **Answering Questions:** I can answer factual questions on almost any topic, from history and science to current events and pop culture.
*   **Summarization:** If you provide me with a long article, document, or text, I can distill it down to the key points, saving you time.
*   **Explanation:** I can explain complex concepts (like quantum physics, blockchain technology, or economic theories) in simple, easy-to-understand terms, using analogies if necessary.
*   **Comparison:** I can compare and contrast different items, theories, or concepts (e.g., "Compare socialism and capitalism").

### ✍️ Writing & Content Creation
*   **Drafting:** I can draft various types of content, including emails, letters, reports, articles, blog posts, and social media captions.
*   **Creative Writing:** Need a story, a poem, a script, or song lyrics? I can generate creative narratives based on your prompts.
*   **Editing and Proofreading:** I can check your writing for grammar, spelling, punctuation, and style consistency.
*   **Tone Adjustment:** I can rewrite text to change its tone—making it more formal, more casual, persuasive, or empathetic.

### 💡 Problem Solving & Brainstorming
*   **Idea Generation:** If you are stuck, I can brainstorm ideas for names, business concepts, gifts, or projects.
*   **Outlining:** I can help structure large projects, academic papers, or presentations by creating detailed outlines.
*   **Problem Solving:** I can walk you through logical problems or help you consider different angles on a difficult decision.
*   **Recipe/Plan Generation:** I can create meal plans, workout routines, or travel itineraries based on your constraints (time, budget, dietary needs).

### 💻 Technical & Academic Assistance
*   **Coding Help:** I can write code snippets in many languages (Python, JavaScript, etc.), explain what existing code does, debug errors, and suggest improvements.
*   **Learning:** I can create study guides, flashcards, and practice quizzes on specific subjects.
*   **Translation:** I can translate text between many different languages.

***

### ❓ To get the best help, please be specific!

Instead of asking, "Tell me about history," try asking:
*   "Explain the causes of the French Revolution in five bullet points."

Instead of asking, "Write me an email," try asking:
*   "Write a polite but firm email to my landlord reminding them that the broken dishwasher needs to be fixed by Friday."

**How can I start helping you right now? Just tell me what you have in mind!**
```

**TODO**

- [ ] Memory with session management
- [ ] CLI
- [ ] Streaming output