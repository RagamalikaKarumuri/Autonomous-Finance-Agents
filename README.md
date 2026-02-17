# Agentic Market Intelligence System
### *Autonomous Multi-Agent Equity Research & Risk Assessment Engine*

This system orchestrates a specialized "crew" of AI agents to perform deep institutional-grade financial analysis. 
##  Key Features
* **Multi-Agent Orchestration**: Built with **CrewAI** to manage specialized agents: a Market Researcher, a Chief Risk Officer, and a Senior Equity Strategist.
* **Privacy-First (Sovereign) AI**: Leverages **Ollama** to run **Llama 3.1 (8B)** and **Llama 3.2 (3B)** locally on Apple Silicon. This ensures sensitive financial queries never leave your local hardware.
* **Deterministic Financial Tooling**: Integrated with **yFinance** and custom Python tools to provide verified stock prices and technical indicators (20-day Moving Averages), eliminating LLM mathematical hallucinations.
* **Automated Risk Intelligence**: Specifically engineered to identify "Bearish" signals such as **FTC regulatory probes**, production bottlenecks, and declining market volume.
* **Institutional Dashboard**: A rich **Streamlit** interface featuring real-time status tracking, interactive metric cards, and automated Markdown report generation.

## Tech Stack
* **Language**: Python 3.12
* **Orchestration**: CrewAI
* **Local LLMs**: Llama 3.1 (8B), Llama 3.2 (3B) via Ollama
* **UI Framework**: Streamlit
* **Data Sources**: yFinance API, Serper Dev (Google Search API)
* **Package Management**: UV

## System Architecture
1.  **Lead Market Data Gatherer**: Resolves company names to tickers and fetches real-time price data using technical analyst tools.
2.  **Chief Risk Officer**: Scans the last 48 hours of news for production delays or regulatory (FTC) hurdles.
3.  **Senior Equity Strategist**: Performs the final synthesis, weighing technicals against risks to provide a Buy/Hold/Sell recommendation and a quantified Sentiment Score.

## Installation & Setup
1.  **Clone the Repository**:
    ```bash
    git clone [https://github.com/RagamalikaKarumuri/Autonomous-Finance-Agents.git](https://github.com/RagamalikaKarumuri/Autonomous-Finance-Agents.git)
    cd Autonomous-Finance-Agents
    ```
2.  **Install Dependencies** (using UV):
    ```bash
    uv sync
    ```
3.  **Configure Environment Variables**:
    Create a `.env` file based on `.env.example` and add your API keys:
    ```text
    SERPER_API_KEY=your_key_here
    ```
4.  **Pull Local Models**:
    ```bash
    ollama pull llama3.1
    ollama pull llama3.2
    ```
5.  **Launch the Dashboard**:
    ```bash
    uv run streamlit run app.py
    ```
