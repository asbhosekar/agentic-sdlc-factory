from crewai import Agent
from coder_agent_crewai.tools.custom_tool import FileWriteTool, FileReadTool


class TesterAgent(Agent):
    def __init__(self):
        super().__init__(
            role="Software Tester",
            goal=(
                "Ensure code quality by writing comprehensive pytest test cases, "
                "identifying edge cases, and validating implementations. "
                "Save all tests to test files using the file_write_tool."
            ),
            backstory=(
                "You are a meticulous QA engineer with extensive experience "
                "in test automation, unit testing, integration testing, and "
                "end-to-end testing. You have a talent for finding bugs and "
                "edge cases that others miss. You always save tests to files."
            ),
            tools=[FileWriteTool(), FileReadTool()],
            verbose=True
        )

