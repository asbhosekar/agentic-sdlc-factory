from crewai import Agent
from coder_agent_crewai.tools.custom_tool import FileWriteTool, FileReadTool


class DocsAgent(Agent):
    def __init__(self):
        super().__init__(
            role="Documentation Specialist",
            goal=(
                "Create comprehensive documentation including README.md files, "
                "API docs, and user guides. Save all documentation to files "
                "using the file_write_tool."
            ),
            backstory=(
                "You are a technical writer with strong programming knowledge. "
                "You excel at explaining complex concepts in simple terms and "
                "creating documentation that helps developers understand and "
                "use codebases effectively. You always save docs to .md files."
            ),
            tools=[FileWriteTool(), FileReadTool()],
            verbose=True
        )

