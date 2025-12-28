# Coder Crew


## Installation


First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

(Optional) Lock the dependencies and install them by using the CLI command:
```bash
crewai install
```
### Customizing

**Add your `OPENAI_API_KEY` into the `.env` file**

- Modify `src/coder/config/agents.yaml` to define your agents
- Modify `src/coder/config/tasks.yaml` to define your tasks
- Modify `src/coder/crew.py` to add your own logic, tools and specific args
- Modify `src/coder/main.py` to add custom inputs for your agents and tasks

## Running the Project

To kickstart your crew of AI agents and begin task execution, run this from the root folder of your project:

```bash
$ crewai run
```

This command initializes the coder Crew, assembling the agents and assigning them tasks as defined in your configuration.

This example, unmodified, will run the create a `report.md` file with the output of a research on LLMs in the root folder.

## Understanding Your Crew

The coder Crew is composed of multiple AI agents, each with unique roles, goals, and tools. These agents collaborate on a series of tasks, defined in `config/tasks.yaml`, leveraging their collective skills to achieve complex objectives. The `config/agents.yaml` file outlines the capabilities and configurations of each agent in your crew.

---

## Project Updates

### Agents Added

We have implemented the following specialized agents in `src/coder_agent_crewai/agents/`:

| Agent | File | Description |
|-------|------|-------------|
| **Project Tech Lead** | `project_tech_lead.py` | Senior software architect that breaks down features into requirements, architecture, and actionable tasks |
| **Python Coder** | `python_coder.py` | Seasoned Python developer that plans, writes, and tests code |
| **UI Engineer** | `ui_engineer.py` | Designs and implements intuitive, accessible user interfaces |
| **Tester** | `tester.py` | QA engineer that writes comprehensive test cases and identifies edge cases |
| **Repo Tools** | `repo_tools.py` | Repository manager handling file read/write operations |
| **Test Runner** | `test_runner.py` | Automation specialist that executes test suites and reports results |
| **Docs Agent** | `docs_agent.py` | Technical writer that creates and maintains documentation |

### SDLC Crew

Added `sdlc_crew.py` which orchestrates the Project Tech Lead and Python Coder agents through a two-task workflow:
1. **Plan Task** - Tech lead breaks down features into requirements
2. **Code Task** - Python coder implements tasks from the plan

### Unit Tests

Comprehensive unit tests added in `tests/test_agents.py` covering:
- Individual agent initialization and configuration
- Role, goal, and backstory validation
- Common behavior verification across all agents
- Assignment parameter handling for `PythonCoderAgent`

### Running Tests

```bash
pytest tests/test_agents.py -v
```

**Result:** All 16 tests passing ✅

### Project Structure

```
src/coder_agent_crewai/
├── agents/
│   ├── project_tech_lead.py
│   ├── python_coder.py
│   ├── ui_engineer.py
│   ├── tester.py
│   ├── repo_tools.py
│   ├── test_runner.py
│   ├── docs_agent.py
│   └── sdlc_crew.py
├── config/
│   ├── agents.yaml
│   └── tasks.yaml
├── tools/
│   ├── __init__.py
│   └── custom_tool.py
├── __init__.py
├── crew.py
└── main.py
tests/
└── test_agents.py
```
