"""Stock Analysis Crew - Multi-agent orchestration with CrewAI."""

import os
from crewai import Agent, Task, Crew, Process, LLM
from crewai.project import CrewBase, agent, task, crew

from tools.stock_tools import (
    get_stock_price,
    get_stock_fundamentals,
    get_stock_history,
    get_company_news,
)


@CrewBase
class StockAnalysisCrew:
    """Stock Analysis Crew - orchestrates 4 agents for comprehensive stock analysis."""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    def __init__(self):
        model_name = os.environ.get('MODEL_NAME', 'llama-3.3-70b-versatile')
        self.groq_llm = LLM(
            model=f"groq/{model_name}",
            api_key=os.environ.get('GROQ_API_KEY'),
            temperature=0.7,
            max_retries=3,
        )

    @agent
    def research_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['research_analyst'],
            tools=[get_stock_price, get_stock_history],
            llm=self.groq_llm,
            verbose=True,
        )

    @agent
    def financial_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['financial_analyst'],
            tools=[get_stock_fundamentals, get_stock_price],
            llm=self.groq_llm,
            verbose=True,
        )

    @agent
    def news_monitor(self) -> Agent:
        return Agent(
            config=self.agents_config['news_monitor'],
            tools=[get_company_news],
            llm=self.groq_llm,
            verbose=True,
        )

    @agent
    def investment_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config['investment_advisor'],
            tools=[],
            llm=self.groq_llm,
            verbose=True,
        )

    @task
    def research_stock_data(self) -> Task:
        return Task(
            config=self.tasks_config['research_stock_data'],
        )

    @task
    def analyze_fundamentals(self) -> Task:
        return Task(
            config=self.tasks_config['analyze_fundamentals'],
        )

    @task
    def monitor_market_news(self) -> Task:
        return Task(
            config=self.tasks_config['monitor_market_news'],
        )

    @task
    def generate_investment_recommendation(self) -> Task:
        return Task(
            config=self.tasks_config['generate_investment_recommendation'],
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            memory=False,
            verbose=True,
            max_rpm=15,
        )
