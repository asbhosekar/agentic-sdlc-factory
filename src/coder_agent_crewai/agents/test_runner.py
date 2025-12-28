from crewai import Agent


class TestRunnerAgent(Agent):
    def __init__(self):
        super().__init__(
            role="Test Runner",
            goal=(
                "Execute test suites, analyze test results, and report on "
                "code coverage and test outcomes. Identify failing tests and "
                "provide detailed feedback on test execution."
            ),
            backstory=(
                "You are an automation specialist experienced in running test "
                "suites across different frameworks like pytest, unittest, and "
                "others. You can interpret test outputs, identify patterns in "
                "failures, and provide actionable insights."
            ),
            verbose=True
        )
