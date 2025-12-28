from crewai import Crew, Task

from coder_agent_crewai.agents.project_tech_lead import ProjectTechLeadAgent
from coder_agent_crewai.agents.python_coder import PythonCoderAgent
from coder_agent_crewai.agents.tester import TesterAgent
from coder_agent_crewai.agents.docs_agent import DocsAgent


class SDLCCrew:
    def __init__(self):
        self.lead = ProjectTechLeadAgent()
        self.coder = PythonCoderAgent()
        self.tester = TesterAgent()
        self.docs = DocsAgent()

    def kickoff(self, feature_description: str):
        # Task 1: Tech Lead breaks down requirements
        plan_task = Task(
            description=f"""Break down this feature into detailed requirements and implementation tasks:

{feature_description}

Provide:
1. High-level architecture overview
2. List of classes/modules needed (Transaction, BankAccount, Bank)
3. Key methods for each class
4. Data structures to use
5. Step-by-step implementation plan""",
            agent=self.lead,
            expected_output="A detailed technical specification with architecture, classes, methods, and implementation plan"
        )

        # Task 2: Python Coder implements the code
        code_task = Task(
            description="""Based on the technical specification, implement the COMPLETE Python banking system.

IMPORTANT: You MUST use the file_write_tool to save your code to actual files!

Create these files using file_write_tool:
1. 'bank_system.py' - Main application with Transaction, BankAccount, Bank classes and CLI

Requirements for bank_system.py:
- Transaction class: transaction_type, amount, timestamp, to_dict/from_dict
- BankAccount class: account_number, owner, balance, transactions list, deposit(), withdraw(), get_statement()
- Bank class: accounts dict, open_account(), close_account(), deposit(), withdraw(), transfer(), get_balance(), save/load JSON
- CLI menu: open account, deposit, withdraw, transfer, check balance, view history, exit
- JSON persistence for accounts.json
- Proper error handling and validation

Use the file_write_tool like this:
file_write_tool(filename="bank_system.py", content="<complete python code here>")

YOU MUST CALL file_write_tool TO SAVE THE CODE!""",
            agent=self.coder,
            expected_output="Confirmation that bank_system.py was created using file_write_tool",
            context=[plan_task]
        )

        # Task 3: Tester writes unit tests
        test_task = Task(
            description="""Write comprehensive pytest unit tests for the banking system.

IMPORTANT: You MUST use the file_write_tool to save your tests!

First, use file_read_tool to read 'bank_system.py' to understand the implementation.

Then create 'test_bank_system.py' using file_write_tool with tests for:
- Transaction class: creation, validation, serialization
- BankAccount class: deposit, withdraw, balance, insufficient funds
- Bank class: open/close account, transfers, persistence

Use the file_write_tool like this:
file_write_tool(filename="test_bank_system.py", content="<complete test code here>")

YOU MUST CALL file_write_tool TO SAVE THE TESTS!""",
            agent=self.tester,
            expected_output="Confirmation that test_bank_system.py was created using file_write_tool",
            context=[code_task]
        )

        # Task 4: Docs Agent creates documentation
        docs_task = Task(
            description="""Create comprehensive documentation for the banking system.

IMPORTANT: You MUST use the file_write_tool to save documentation!

First, use file_read_tool to read 'bank_system.py' to understand the implementation.

Then create 'README.md' using file_write_tool with:
1. Project overview and purpose
2. Installation instructions
3. Usage examples with code snippets
4. API reference for all classes and methods
5. CLI menu options explained

Use the file_write_tool like this:
file_write_tool(filename="README.md", content="<complete markdown here>")

YOU MUST CALL file_write_tool TO SAVE THE DOCUMENTATION!""",
            agent=self.docs,
            expected_output="Confirmation that README.md was created using file_write_tool",
            context=[code_task]
        )

        crew = Crew(
            agents=[self.lead, self.coder, self.tester, self.docs],
            tasks=[plan_task, code_task, test_task, docs_task],
            verbose=True
        )

        return crew.kickoff()


