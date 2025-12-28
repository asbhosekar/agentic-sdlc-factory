from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import os


class FileWriteToolInput(BaseModel):
    """Input schema for FileWriteTool."""
    filename: str = Field(..., description="The name of the file to create (e.g., 'bank_system.py')")
    content: str = Field(..., description="The complete content to write to the file")


class FileWriteTool(BaseTool):
    name: str = "file_write_tool"
    description: str = (
        "Use this tool to create and write Python code files. "
        "Provide the filename and the complete code content. "
        "Files will be saved to the output/banking_system directory."
    )
    args_schema: Type[BaseModel] = FileWriteToolInput

    def _run(self, filename: str, content: str) -> str:
        """Write content to a file in the output directory."""
        # Create output directory
        output_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'output', 'banking_system')
        os.makedirs(output_dir, exist_ok=True)
        
        filepath = os.path.join(output_dir, filename)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            return f"✓ Successfully created file: {filepath}"
        except Exception as e:
            return f"✗ Error writing file: {str(e)}"


class FileReadToolInput(BaseModel):
    """Input schema for FileReadTool."""
    filename: str = Field(..., description="The name of the file to read")


class FileReadTool(BaseTool):
    name: str = "file_read_tool"
    description: str = (
        "Use this tool to read the contents of a file from the output directory. "
        "Useful for reviewing code that was previously written."
    )
    args_schema: Type[BaseModel] = FileReadToolInput

    def _run(self, filename: str) -> str:
        """Read content from a file in the output directory."""
        output_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'output', 'banking_system')
        filepath = os.path.join(output_dir, filename)
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            return f"✗ File not found: {filepath}"
        except Exception as e:
            return f"✗ Error reading file: {str(e)}"

