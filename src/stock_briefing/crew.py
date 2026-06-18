from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewdemoapp.tools.custom_tool import get_stock_data


@CrewBase
class StockBriefing():
    """StockBriefing crew"""

    agents: list[BaseAgent]
    tasks: list[Task]

    @agent
    def collector(self) -> Agent:
        return Agent(
            config=self.agents_config['collector'],  # type: ignore[index]
            tools=[get_stock_data],
            verbose=True
        )

    @agent
    def summarizer(self) -> Agent:
        return Agent(
            config=self.agents_config['summarizer'],  # type: ignore[index]
            verbose=True
        )

    @agent
    def risk_checker(self) -> Agent:
        return Agent(
            config=self.agents_config['risk_checker'],  # type: ignore[index]
            verbose=True
        )

    @task
    def collect_task(self) -> Task:
        return Task(
            config=self.tasks_config['collect_task'],  # type: ignore[index]
        )

    @task
    def summarizer_task(self) -> Task:
        return Task(
            config=self.tasks_config['summarizer_task'],  # type: ignore[index]
        )

    @task
    def risk_task(self) -> Task:
        return Task(
            config=self.tasks_config['risk_task'],  # type: ignore[index]
        )

    @crew
    def crew(self) -> Crew:
        """Creates the StockBriefing crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
