from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool
from crewai.tools import tool
import yfinance as yf
import os

@CrewBase
class FinancialAnalystCrew():
    """Autonomous Equity Research Engine (Local-First Architecture)"""
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    def get_local_llm(self):
        return LLM(model="ollama/llama3.1", base_url="http://localhost:11434")

    def get_fast_llm(self):
        return LLM(model="ollama/llama3.2", base_url="http://localhost:11434")
    
    # Updated crew.py snippet
    @tool("technical_analyst_tool")
    def technical_analyst_tool(symbol: str, **kwargs):
        """Fetches market data. Input MUST be a ticker string like 'AAPL'."""
        symbol = str(symbol).strip().upper()
        try:
            ticker_obj = yf.Ticker(symbol)
            full_name = ticker_obj.info.get('longName', symbol)
            hist = ticker_obj.history(period="1mo")
            price = hist['Close'].iloc[-1]
            ma20 = hist['Close'].rolling(window=20).mean().iloc[-1]
            trend = "Bullish" if price > ma20 else "Bearish"
            return f"DATA: {full_name} ({symbol}) | Price: ${price:.2f} | 20-Day MA: ${ma20:.2f} | Signal: {trend}"
        except Exception as e:
            return f"Error: {str(e)}"
        
        try:
            ticker_obj = yf.Ticker(symbol)
            # Get the actual full name (e.g., "Apple Inc.")
            full_name = ticker_obj.info.get('longName', symbol)
            hist = ticker_obj.history(period="1mo")
            if hist.empty: return f"Error: No data for {symbol}"
            
            ma20 = hist['Close'].rolling(window=20).mean().iloc[-1]
            current_price = hist['Close'].iloc[-1]
            trend = "Bullish" if current_price > ma20 else "Bearish"
            return f"DATA: {full_name} ({symbol}) | Price: ${current_price:.2f} | 20-Day MA: ${ma20:.2f} | Signal: {trend}"
        except Exception as e:
            return f"Error: {str(e)}"

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'],
            llm=self.get_fast_llm(),
            tools=[self.technical_analyst_tool, SerperDevTool()],
            verbose=True,
            max_iter=3
        )

    @agent
    def risk_manager(self) -> Agent:
        return Agent(
            config=self.agents_config['risk_manager'],
            llm=self.get_local_llm(),
            tools=[SerperDevTool()],
            verbose=True
        )

    @agent
    def analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['analyst'],
            llm=self.get_local_llm(),
            verbose=True
        )

    @task
    def research_task(self) -> Task:
        return Task(config=self.tasks_config['research_task'])

    @task
    def risk_assessment_task(self) -> Task:
        return Task(config=self.tasks_config['risk_assessment_task'])

    @task
    def reporting_task(self) -> Task:
        # Added specific formatting instructions to fix your UI issues
        prompt_cleanup = (
            "Ensure ALL companies are referred to by their FULL NAMES. "
            "Explain the FTC as the 'Federal Trade Commission (Regulatory Body)'. "
            "Define the Risk Score as the probability of negative price impact. "
            "Clarify that 'Hold' means maintaining current position without new buying."
        )
        return Task(
            config=self.tasks_config['reporting_task'], 
            description=self.tasks_config['reporting_task']['description'] + prompt_cleanup,
            output_file='final_analysis.md'
        )

    @crew
    def crew(self) -> Crew:
        return Crew(agents=self.agents, tasks=self.tasks, process=Process.sequential, verbose=True)