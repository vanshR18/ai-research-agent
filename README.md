# AI Research Agent

A multi-agent AI research system that searches the web, analyzes
relevant sources, generates a structured research report, and
critically reviews the final output.

## Architecture

User Topic
    ↓
Search Agent
    ↓
Reader Agent
    ↓
Writer Chain
    ↓
Critic Chain
    ↓
Final Research Report

## Features

- Web-based research
- Recent source discovery
- Source scraping and analysis
- AI-generated research reports
- Automated report critique
- Live pipeline progress
- Streamlit interface
- Downloadable research reports

## Tech Stack

- Python
- Streamlit
- LangChain
- LangGraph
- OpenAI
- Web search
- BeautifulSoup

## Pipeline

### Search

Finds recent and reliable information about the user's topic.

### Read

Selects relevant sources and extracts deeper information.

### Write

Combines the research into a structured report.

### Critique

Reviews the report for accuracy, clarity, weaknesses, and missing evidence.

## Running Locally

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd ai-research-agent
