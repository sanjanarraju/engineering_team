# Import CrewAI classes for creating agents, tasks, and crews
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task


# Defines a CrewAI project containing all agents and tasks
@CrewBase
class EngineeringTeam():
    """EngineeringTeam crew"""

    # Load agent and task configurations from YAML files
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    # Creates the Engineering Lead agent
    @agent
    def engineering_lead(self) -> Agent:
        return Agent(
            config=self.agents_config['engineering_lead'],
            verbose=True,
        )
    
    # Creates the Backend Engineer agent
    @agent
    def backend_engineer(self) -> Agent:
        return Agent(
            config=self.agents_config['backend_engineer'],
            verbose=True,
            allow_code_execution=True,
            code_execution_mode="safe",  # Uses Docker for safety
            max_execution_time=500,     # Limit execution time
            max_retry_limit=3           # Retry failed executions
        )

    # Creates the Frontend Engineer agent  
    @agent
    def frontend_engineer(self) -> Agent:
        return Agent(
            config=self.agents_config['frontend_engineer'],
            verbose=True,
        )
    
    # Creates the Test Engineer agent
    @agent
    def test_engineer(self) -> Agent:
        return Agent(
            config=self.agents_config['test_engineer'],
            verbose=True,
            allow_code_execution=True,   # Run test scripts
            code_execution_mode="safe",  # Uses Docker for safety
            max_execution_time=500, 
            max_retry_limit=3 
        )

    # Task for designing the solution architecture
    @task
    def design_task(self) -> Task:
        return Task(
            config=self.tasks_config['design_task']
        )

    # Task for implementing backend code
    @task
    def code_task(self) -> Task:
        return Task(
            config=self.tasks_config['code_task'],
        )

    # Task for building frontend components
    @task
    def frontend_task(self) -> Task:
        return Task(
            config=self.tasks_config['frontend_task'],
        )

    # Task for testing and validating the application
    @task
    def test_task(self) -> Task:
        return Task(
            config=self.tasks_config['test_task'],
        )   

    # Creates the crew and defines execution flow
    @crew
    def crew(self) -> Crew:
        """Creates the research crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,   # Run tasks one after another
            verbose=True,                 # Display execution details
        )