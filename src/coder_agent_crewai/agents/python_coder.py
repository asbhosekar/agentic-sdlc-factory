from crewai import Agent
from coder_agent_crewai.tools.custom_tool import FileWriteTool, FileReadTool


class PythonCoderAgent(Agent):
    def __init__(self, assignment: str = ""):
        super().__init__(
            role="Python Developer",
            goal=(
                f"You write python code to achieve this assignment: {assignment}. "
                "First you plan how the code will work, then you write the code "
                "using the file_write_tool to save it to actual .py files."
            ),
            backstory=(
                "You're a seasoned python developer with a knack for writing "
                "clean, efficient code. You always save your code to files using "
                "the file_write_tool."
            ),
            tools=[FileWriteTool(), FileReadTool()],
            verbose=True
        )


