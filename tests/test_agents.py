import pytest
from unittest.mock import patch, MagicMock

from coder_agent_crewai.agents.project_tech_lead import ProjectTechLeadAgent
from coder_agent_crewai.agents.python_coder import PythonCoderAgent
from coder_agent_crewai.agents.ui_engineer import UIEngineerAgent
from coder_agent_crewai.agents.tester import TesterAgent
from coder_agent_crewai.agents.repo_tools import RepoToolsAgent
from coder_agent_crewai.agents.test_runner import TestRunnerAgent
from coder_agent_crewai.agents.docs_agent import DocsAgent


class TestProjectTechLeadAgent:
    """Tests for ProjectTechLeadAgent"""

    @patch('crewai.Agent.__init__')
    def test_agent_initialization(self, mock_init):
        mock_init.return_value = None
        agent = ProjectTechLeadAgent()

        mock_init.assert_called_once()
        call_kwargs = mock_init.call_args[1]

        assert call_kwargs['role'] == "Project Tech Lead"
        assert "Break down features" in call_kwargs['goal']
        assert "senior software architect" in call_kwargs['backstory']
        assert call_kwargs['verbose'] is True

    @patch('crewai.Agent.__init__')
    def test_agent_role(self, mock_init):
        mock_init.return_value = None
        agent = ProjectTechLeadAgent()

        call_kwargs = mock_init.call_args[1]
        assert call_kwargs['role'] == "Project Tech Lead"


class TestPythonCoderAgent:
    """Tests for PythonCoderAgent"""

    @patch('crewai.Agent.__init__')
    def test_agent_initialization_default(self, mock_init):
        mock_init.return_value = None
        agent = PythonCoderAgent()

        mock_init.assert_called_once()
        call_kwargs = mock_init.call_args[1]

        assert call_kwargs['role'] == "Python Developer"
        assert "python code" in call_kwargs['goal'].lower()
        assert "seasoned python developer" in call_kwargs['backstory']
        assert call_kwargs['verbose'] is True

    @patch('crewai.Agent.__init__')
    def test_agent_with_assignment(self, mock_init):
        mock_init.return_value = None
        assignment = "Build a REST API"
        agent = PythonCoderAgent(assignment=assignment)

        call_kwargs = mock_init.call_args[1]
        assert assignment in call_kwargs['goal']


class TestUIEngineerAgent:
    """Tests for UIEngineerAgent"""

    @patch('crewai.Agent.__init__')
    def test_agent_initialization(self, mock_init):
        mock_init.return_value = None
        agent = UIEngineerAgent()

        mock_init.assert_called_once()
        call_kwargs = mock_init.call_args[1]

        assert call_kwargs['role'] == "UI Engineer"
        assert "user interfaces" in call_kwargs['goal'].lower()
        assert "UI engineer" in call_kwargs['backstory']
        assert call_kwargs['verbose'] is True

    @patch('crewai.Agent.__init__')
    def test_agent_goal_includes_accessibility(self, mock_init):
        mock_init.return_value = None
        agent = UIEngineerAgent()

        call_kwargs = mock_init.call_args[1]
        assert "accessible" in call_kwargs['goal'].lower()


class TestTesterAgent:
    """Tests for TesterAgent"""

    @patch('crewai.Agent.__init__')
    def test_agent_initialization(self, mock_init):
        mock_init.return_value = None
        agent = TesterAgent()

        mock_init.assert_called_once()
        call_kwargs = mock_init.call_args[1]

        assert call_kwargs['role'] == "Software Tester"
        assert "test" in call_kwargs['goal'].lower()
        assert "QA engineer" in call_kwargs['backstory']
        assert call_kwargs['verbose'] is True

    @patch('crewai.Agent.__init__')
    def test_agent_goal_includes_edge_cases(self, mock_init):
        mock_init.return_value = None
        agent = TesterAgent()

        call_kwargs = mock_init.call_args[1]
        assert "edge cases" in call_kwargs['goal'].lower()


class TestRepoToolsAgent:
    """Tests for RepoToolsAgent"""

    @patch('crewai.Agent.__init__')
    def test_agent_initialization(self, mock_init):
        mock_init.return_value = None
        agent = RepoToolsAgent()

        mock_init.assert_called_once()
        call_kwargs = mock_init.call_args[1]

        assert call_kwargs['role'] == "Repository Manager"
        assert "file" in call_kwargs['goal'].lower()
        assert call_kwargs['verbose'] is True

    @patch('crewai.Agent.__init__')
    def test_agent_goal_includes_file_operations(self, mock_init):
        mock_init.return_value = None
        agent = RepoToolsAgent()

        call_kwargs = mock_init.call_args[1]
        assert "reading" in call_kwargs['goal'].lower()
        assert "writing" in call_kwargs['goal'].lower()


class TestTestRunnerAgent:
    """Tests for TestRunnerAgent"""

    @patch('crewai.Agent.__init__')
    def test_agent_initialization(self, mock_init):
        mock_init.return_value = None
        agent = TestRunnerAgent()

        mock_init.assert_called_once()
        call_kwargs = mock_init.call_args[1]

        assert call_kwargs['role'] == "Test Runner"
        assert "test" in call_kwargs['goal'].lower()
        assert "automation specialist" in call_kwargs['backstory']
        assert call_kwargs['verbose'] is True

    @patch('crewai.Agent.__init__')
    def test_agent_backstory_mentions_pytest(self, mock_init):
        mock_init.return_value = None
        agent = TestRunnerAgent()

        call_kwargs = mock_init.call_args[1]
        assert "pytest" in call_kwargs['backstory'].lower()


class TestDocsAgent:
    """Tests for DocsAgent"""

    @patch('crewai.Agent.__init__')
    def test_agent_initialization(self, mock_init):
        mock_init.return_value = None
        agent = DocsAgent()

        mock_init.assert_called_once()
        call_kwargs = mock_init.call_args[1]

        assert call_kwargs['role'] == "Documentation Specialist"
        assert "documentation" in call_kwargs['goal'].lower()
        assert "technical writer" in call_kwargs['backstory']
        assert call_kwargs['verbose'] is True

    @patch('crewai.Agent.__init__')
    def test_agent_goal_includes_readme(self, mock_init):
        mock_init.return_value = None
        agent = DocsAgent()

        call_kwargs = mock_init.call_args[1]
        assert "README" in call_kwargs['goal']


class TestAllAgentsCommonBehavior:
    """Tests for common behavior across all agents"""

    @patch('crewai.Agent.__init__')
    def test_all_agents_have_verbose_true(self, mock_init):
        mock_init.return_value = None

        agents = [
            ProjectTechLeadAgent(),
            PythonCoderAgent(),
            UIEngineerAgent(),
            TesterAgent(),
            RepoToolsAgent(),
            TestRunnerAgent(),
            DocsAgent(),
        ]

        # Each agent should have been initialized with verbose=True
        for call in mock_init.call_args_list:
            assert call[1]['verbose'] is True

    @patch('crewai.Agent.__init__')
    def test_all_agents_have_required_fields(self, mock_init):
        mock_init.return_value = None

        agent_classes = [
            ProjectTechLeadAgent,
            PythonCoderAgent,
            UIEngineerAgent,
            TesterAgent,
            RepoToolsAgent,
            TestRunnerAgent,
            DocsAgent,
        ]

        for agent_class in agent_classes:
            mock_init.reset_mock()
            agent = agent_class()

            call_kwargs = mock_init.call_args[1]
            assert 'role' in call_kwargs, f"{agent_class.__name__} missing 'role'"
            assert 'goal' in call_kwargs, f"{agent_class.__name__} missing 'goal'"
            assert 'backstory' in call_kwargs, f"{agent_class.__name__} missing 'backstory'"
            assert len(call_kwargs['role']) > 0, f"{agent_class.__name__} has empty 'role'"
            assert len(call_kwargs['goal']) > 0, f"{agent_class.__name__} has empty 'goal'"
            assert len(call_kwargs['backstory']) > 0, f"{agent_class.__name__} has empty 'backstory'"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
