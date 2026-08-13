# AI Research Agent

> An autonomous multi-agent research system that searches the web, analyzes relevant sources, generates a structured research report, and critically reviews its own output.

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-red?style=for-the-badge&logo=streamlit)](https://ai-research-agent-mtr8kuej3b6ugpxsbzb87g.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.12+-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-Agentic-blue?style=for-the-badge)](https://www.langchain.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-red?style=for-the-badge&logo=streamlit)](https://streamlit.io/)

---

## Overview

AI Research Agent is a multi-agent research application designed to automate the process of researching a topic and turning the gathered information into a structured report.

Instead of relying on a single LLM call, the application separates the research workflow into specialized stages:

```text
User Topic
    |
    v
+----------------+
|  Search Agent  |
+----------------+
    |
    v
+----------------+
|  Reader Agent  |
+----------------+
    |
    v
+----------------+
|  Writer Chain  |
+----------------+
    |
    v
+----------------+
|  Critic Chain  |
+----------------+
    |
    v
Final Research Report
```

Each stage has a specific responsibility. The goal is to make the research process more structured, observable, and modular.

---
## Demo

Live Application: [AI Research Agent](https://ai-research-agent-mtr8kuej3b6ugpxsbzb87g.streamlit.app/)
---

## Example Topics

* Impact of artificial intelligence on software development
* Future of renewable energy
* How quantum computing could affect cryptography
* Evolution of large language models
* AI agents in enterprise software
* Future of autonomous vehicles

---

## How It Works

The application follows a four-stage research pipeline.

### 1. Search Agent

The Search Agent receives the user's research topic and searches for recent and reliable information.

Responsibilities:

* Understanding the research topic
* Finding relevant information
* Identifying useful sources
* Gathering recent evidence
* Returning search results to the pipeline

The agent uses a web-search tool rather than relying entirely on the model's internal knowledge.

### 2. Reader Agent

The Reader Agent takes the search results and identifies a relevant source, then uses the scraping tool to extract deeper information from that source.

Responsibilities:

* Identify a useful URL
* Retrieve the source
* Extract relevant content
* Provide additional context for the writer

This separates **finding information** from **understanding source material**.

### 3. Writer Chain

The Writer Chain combines search results and scraped source content into research context, which the writer LLM turns into a structured report containing:

* Introduction
* Key Findings
* Conclusion
* Sources

The writer receives the research gathered by the previous stages instead of starting from an empty context.

### 4. Critic Chain

The final stage evaluates the generated report, checking:

* Overall quality
* Strengths
* Missing information
* Clarity
* Weaknesses
* Evidence quality
* Areas for improvement

The critic produces a structured review:

```text
Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
...
```

This provides a second-pass evaluation of the generated research.

---

## Architecture

```text
                         +----------------+
                         |      User      |
                         +-------+--------+
                                 |
                                 v
                         +----------------+
                         |  Streamlit UI  |
                         +-------+--------+
                                 |
                                 v
                    +-------------------------+
                    |    Research Pipeline    |
                    +-----------+-------------+
                                |
              +-----------------+------------------+
              |                 |                  |
              v                 v                  v
       +-------------+   +-------------+   +-------------+
       | Search      |   | Reader      |   | Writer      |
       | Agent       |   | Agent       |   | Chain       |
       +------+------+   +------+------+   +------+------+
              |                 |                  |
              +-----------------+------------------+
                                |
                                v
                         +-------------+
                         | Critic      |
                         | Chain       |
                         +------+------+
                                |
                                v
                         +-------------+
                         | Final       |
                         | Research    |
                         | Output      |
                         +-------------+
```

---

## Technology Stack

**Python** — Core programming language used to implement the application and research pipeline.

**Streamlit** — Builds the web interface and deploys the application. The UI provides:

* Research topic input
* Pipeline status
* Search results
* Source analysis
* Final report
* Critical review
* Report download

**LangChain** — Used to construct the agents and LLM processing chains. Separate agents handle search and source reading, while the writing and critique stages use reusable prompt chains.

**LangGraph / LangChain Agents** — The agent architecture allows the Search and Reader components to interact with tools while maintaining a structured workflow.

**Google Gemini** — Used through LangChain's Google GenAI integration. Current model: `gemini-3.5-flash-lite`, designed for low-latency, cost-efficient workloads with support for function calling, structured outputs, and agentic workflows.

**BeautifulSoup / HTTP tools** — Used by the source-reading functionality to retrieve and extract information from web pages.

---

## Project Structure

```text
ai-research-agent/
│
├── app.py
├── pipeline.py
├── agents.py
├── tools.py
├── requirements.txt
├── README.md
└── .gitignore
```

**`app.py`** — Streamlit user interface: page configuration, styling, research topic input, starting the pipeline, displaying research results, source analysis, final report, critic feedback, and report download.

**`pipeline.py`** — Main research workflow (`Search → Read → Write → Critique`). Maintains the state of the research process and returns the completed result to the Streamlit application.

**`agents.py`** — LLM configuration, Search Agent, Reader Agent, Writer Chain, and Critic Chain. Keeps the AI logic separate from the UI.

**`tools.py`** — External tools used by the agents (`web_search`, `scrape_url`) that let agents interact with external information sources.

**`requirements.txt`** — Python dependencies required to run the application.

**`.gitignore`** — Prevents sensitive and unnecessary files from being committed (`.env`, `venv/`, `__pycache__/`, `.streamlit/secrets.toml`).

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/vanshR18/ai-research-agent.git
cd ai-research-agent
```

### 2. Create a virtual environment

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

The application requires an API key for the Gemini model. Create a local `.env` file:

```env
GOOGLE_API_KEY=your_api_key_here
TAVILY_API_KEY= tavily key here   #for web scrapping
```

---

## Running Locally

```bash
streamlit run app.py
```

The application will normally become available at `http://localhost:8501`.

---

## Example Workflow

Suppose the user enters:

```text
How is AI changing software development in 2026?
```

The application processes the request as follows:

```text
User Input
    |
    v
Search Agent  --> finds relevant sources
    |
    v
Reader Agent  --> selects source, extracts deeper content
    |
    v
Writer        --> combines evidence, generates report
    |
    v
Critic        --> evaluates report, identifies weaknesses
    |
    v
Final Output
```

The user receives: search results, source analysis, the final research report, a critical review, and a downloadable report.

---

## Why a Multi-Agent Architecture?

A single LLM call could theoretically generate a research report. However, separating the workflow into specialized components provides several advantages.

**Separation of responsibilities** — Search finds, Read understands, Write synthesizes, Critique evaluates. This makes the system easier to reason about and modify.

**Better modularity** — Each component can be independently replaced or improved (e.g., swapping the search provider) without rewriting the writer or critic.

**Improved observability** — Instead of presenting only a final answer, the user can inspect search results, source analysis, the final report, and critic feedback.

**Easier future expansion** — The architecture can be extended with additional stages such as source verification, fact extraction, and citation verification.

---

## Key Features

* **Multi-Agent Research** — Specialized agents collaborate to complete the research workflow.
* **Web Search** — Searches for current information instead of relying solely on model knowledge.
* **Source Reading** — Relevant sources are scraped and analyzed for additional context.
* **Structured Reports** — The writer generates reports with a consistent structure.
* **Automated Critique** — The generated report is evaluated by a separate critic stage.
* **Streamlit Interface** — A clean browser-based interface makes the system easy to use.
* **Downloadable Reports** — Generated reports can be downloaded directly from the application.
* **Cloud Deployment** — Deployed using Streamlit Community Cloud.

---

## Deployment

The application is deployed using Streamlit Community Cloud, connected directly to the GitHub repository:

```text
GitHub Repository
       |
       v
Streamlit Community Cloud
       |
       v
Install requirements.txt
       |
       v
Load application secrets
       |
       v
Run app.py
       |
       v
Public Streamlit URL
```

Streamlit Community Cloud supports configuring the repository, branch, entrypoint, Python version, and application secrets during deployment.



## Limitations

This project is designed as an experimental research automation system and should not be treated as a fully autonomous fact-checking system.

* Search results may contain inaccurate information.
* Web pages may change or become unavailable.
* Scraped content may be incomplete.
* Generated reports can contain hallucinations.
* The critic is itself an LLM and can make incorrect judgments.
* Source quality depends partly on the search results returned.
* API availability and rate limits can affect execution.
* Some websites may prevent automated scraping.

For high-stakes research, information should always be independently verified.

---

## Future Improvements

* **Source Verification** — Add a dedicated verification agent that compares claims across multiple sources.
* **Citation Extraction** — Automatically extract and attach citations to individual claims.
* **Multiple Sources** — Analyze several independent sources instead of a single one.
* **Parallel Research** — Run multiple search agents simultaneously for different aspects of the topic.
* **Fact Checking** — Add a dedicated fact-checking stage after report generation.
* **Human-in-the-Loop** — Allow users to approve or reject sources before the writing stage.
* **Research Memory** — Store previous research sessions and build upon previous findings.
* **Better Source Ranking** — Rank sources by authority, recency, relevance, and cross-source agreement.
* **Streaming** — Display agent responses and intermediate reasoning/status updates progressively.
* **Research Export** — Support additional formats such as PDF, Markdown, DOCX, and JSON.

---

## Author

**Rohit Pal**
GitHub: [@vanshR18](https://github.com/vanshR18)

Built as a portfolio project exploring multi-agent AI systems and autonomous research workflows.

---

## License

This project is intended for educational and portfolio purposes. Add an appropriate open-source license if you plan to distribute or modify the project publicly.
