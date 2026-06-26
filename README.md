# EngineeringTeam Crew

Welcome to the EngineeringTeam Crew project. Our goal is to enable agents to collaborate effectively on complex tasks, maximizing their collective intelligence and capabilities.

## Installation

Make sure you have Python >=3.10 <3.13 installed. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

```bash
crewai install
```
### Customizing

**Add your `OPENAI_API_KEY` into the `.env` file**

- Modify `src/engineering_team/config/agents.yaml` to define your agents
- Modify `src/engineering_team/config/tasks.yaml` to define your tasks
- Modify `src/engineering_team/crew.py` to add your own logic, tools and specific args
- Modify `src/engineering_team/main.py` to add custom inputs for your agents and tasks

## Running the Project

To kickstart your crew of AI agents and begin task execution, run this from the root folder of your project:

```bash
uv add gradio
$ crewai run
```
After this finishes running, a folder called 'output' will be created. Navigate to 'output' and run:
```bash
cd output
uv run app.py
```

This command initializes the engineering_team Crew, assembling the agents and assigning them tasks as defined in your configuration.

This example, unmodified, will run the create a `report.md` file with the output of a research on LLMs.

## Understanding Your Crew

The engineering_team Crew is composed of multiple AI agents, each with unique roles, goals, and tools. These agents collaborate on a series of tasks, defined in `config/tasks.yaml`, leveraging their collective skills to achieve complex objectives. The `config/agents.yaml` file outlines the capabilities and configurations of each agent in crew.


<img width="967" height="758" alt="Screenshot 2026-06-25 at 6 31 34 PM" src="https://github.com/user-attachments/assets/dd717bed-590c-4863-980d-87fc95fc2446" />

<img width="973" height="467" alt="Screenshot 2026-06-25 at 6 33 20 PM" src="https://github.com/user-attachments/assets/003a99ab-63fd-41d3-b212-0a239e39b19b" />

<img width="295" height="131" alt="Screenshot 2026-06-25 at 6 40 38 PM" src="https://github.com/user-attachments/assets/19d40315-35c0-4b79-b628-7cee7af545e3" />

<img width="989" height="562" alt="Screenshot 2026-06-25 at 6 41 18 PM" src="https://github.com/user-attachments/assets/7f95791b-22af-418f-812c-4f9f01b12509" />




