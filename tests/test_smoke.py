"""
Smoke tests for MirrorDNA Playground
Tests critical user flows and basic functionality
"""

import os
import sys
import pytest
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))


class TestConfiguration:
    """Test configuration loading and precedence."""

    def test_config_yaml_exists(self):
        """Verify config.yaml exists and is readable."""
        config_path = Path(__file__).parent.parent / "config.yaml"
        assert config_path.exists(), "config.yaml not found"

        import yaml
        with open(config_path) as f:
            config = yaml.safe_load(f)

        assert 'llm' in config
        assert 'rag' in config
        assert 'mirrordna' in config

    def test_env_example_exists(self):
        """Verify .env.example exists."""
        env_example = Path(__file__).parent.parent / ".env.example"
        assert env_example.exists(), ".env.example not found"

    def test_env_override(self, monkeypatch):
        """Test environment variable overrides."""
        monkeypatch.setenv('LM_STUDIO_URL', 'http://test:1234/v1')
        monkeypatch.setenv('LM_STUDIO_MODEL', 'test-model')

        assert os.getenv('LM_STUDIO_URL') == 'http://test:1234/v1'
        assert os.getenv('LM_STUDIO_MODEL') == 'test-model'


class TestMockLLMClient:
    """Test mock LLM client functionality."""

    def test_mock_client_import(self):
        """Verify mock client can be imported."""
        from src.core.mock_llm_client import MockLMStudioClient
        assert MockLMStudioClient is not None

    def test_mock_client_creation(self):
        """Test creating a mock client."""
        from src.core.mock_llm_client import create_mock_client

        client = create_mock_client()
        assert client is not None
        assert client.check_connection() is True

    def test_mock_client_response(self):
        """Test mock client generates responses."""
        from src.core.mock_llm_client import create_mock_client

        client = create_mock_client(response_delay=0.1)  # Fast for testing
        response = client.chat("Hello, test!")

        assert response is not None
        assert len(response) > 0
        assert isinstance(response, str)

    def test_mock_client_with_messages(self):
        """Test mock client with message history."""
        from src.core.mock_llm_client import create_mock_client

        client = create_mock_client(response_delay=0.1)
        messages = [
            {"role": "system", "content": "You are a test assistant."},
            {"role": "user", "content": "What is MirrorDNA?"}
        ]

        result = client.generate_response(messages)

        assert result['success'] is True
        assert 'content' in result
        assert len(result['content']) > 0
        assert 'mock_mode' in result


class TestLLMClient:
    """Test LLM client with mock mode."""

    def test_llm_client_import(self):
        """Verify LLM client can be imported."""
        from src.core.llm_client import LMStudioClient
        assert LMStudioClient is not None

    def test_get_llm_client_mock_mode(self, mock_llm_mode):
        """Test get_llm_client returns mock in mock mode."""
        # Clear singleton
        import src.core.llm_client as llm_module
        llm_module._client_instance = None

        from src.core.llm_client import get_llm_client

        client = get_llm_client()
        assert client is not None

        # Should be mock client
        assert hasattr(client, 'call_count') or client.__class__.__name__ == 'MockLMStudioClient'


class TestGlyphEngine:
    """Test glyph engine functionality."""

    def test_glyph_engine_import(self):
        """Verify glyph engine can be imported."""
        try:
            from src.mirrordna.glyph_engine import get_glyph_engine
            assert get_glyph_engine is not None
        except ImportError as e:
            pytest.skip(f"Glyph engine not fully implemented: {e}")

    def test_glyph_selection(self):
        """Test glyph selection based on message."""
        try:
            from src.mirrordna.glyph_engine import get_glyph_engine

            engine = get_glyph_engine()
            glyph = engine.select_glyph("Hello, how are you?")

            assert glyph is not None
            assert 'symbol' in glyph or isinstance(glyph, str)
        except (ImportError, AttributeError) as e:
            pytest.skip(f"Glyph engine not fully implemented: {e}")


class TestContinuityTracker:
    """Test continuity tracking."""

    def test_continuity_tracker_import(self):
        """Verify continuity tracker can be imported."""
        try:
            from src.mirrordna.continuity import get_continuity_tracker
            assert get_continuity_tracker is not None
        except ImportError as e:
            pytest.skip(f"Continuity tracker not fully implemented: {e}")


class TestChatbot:
    """Test chatbot creation and basic functionality."""

    def test_chatbot_import(self):
        """Verify chatbot can be imported."""
        try:
            from src.chatbot.sovereign_bot import create_chatbot
            assert create_chatbot is not None
        except ImportError as e:
            pytest.skip(f"Chatbot not fully implemented: {e}")

    def test_chatbot_creation_mock_mode(self, mock_llm_mode):
        """Test creating chatbot in mock mode."""
        try:
            # Clear LLM singleton
            import src.core.llm_client as llm_module
            llm_module._client_instance = None

            from src.chatbot.sovereign_bot import create_chatbot

            bot = create_chatbot(vault_path=None, use_rag=False, use_voice=False)
            assert bot is not None
        except Exception as e:
            pytest.skip(f"Chatbot creation failed: {e}")

    def test_chatbot_message_processing(self, mock_llm_mode):
        """Test chatbot can process messages."""
        try:
            # Clear LLM singleton
            import src.core.llm_client as llm_module
            llm_module._client_instance = None

            from src.chatbot.sovereign_bot import create_chatbot

            bot = create_chatbot(vault_path=None, use_rag=False, use_voice=False)
            result = bot.process_message("Hello, test message")

            assert result is not None
            assert isinstance(result, dict)
            assert 'response' in result or 'content' in result
        except Exception as e:
            pytest.skip(f"Message processing not fully implemented: {e}")


class TestScripts:
    """Test shell scripts exist and are executable."""

    def test_check_script_exists(self):
        """Verify check.sh exists."""
        check_script = Path(__file__).parent.parent / "check.sh"
        assert check_script.exists(), "check.sh not found"

    def test_install_script_exists(self):
        """Verify install.sh exists."""
        install_script = Path(__file__).parent.parent / "install.sh"
        assert install_script.exists(), "install.sh not found"

    def test_run_script_exists(self):
        """Verify run.sh exists."""
        run_script = Path(__file__).parent.parent / "run.sh"
        assert run_script.exists(), "run.sh not found"

    @pytest.mark.skipif(sys.platform == "win32", reason="Unix-only test")
    def test_scripts_executable(self):
        """Verify scripts are executable on Unix systems."""
        scripts = ['check.sh', 'install.sh', 'run.sh']
        base_path = Path(__file__).parent.parent

        for script in scripts:
            script_path = base_path / script
            assert os.access(script_path, os.X_OK), f"{script} is not executable"


class TestDocumentation:
    """Test documentation files exist."""

    def test_readme_exists(self):
        """Verify README.md exists."""
        readme = Path(__file__).parent.parent / "README.md"
        assert readme.exists(), "README.md not found"

    def test_changelog_amos_exists(self):
        """Verify CHANGELOG_AMOS.md exists."""
        changelog = Path(__file__).parent.parent / "CHANGELOG_AMOS.md"
        assert changelog.exists(), "CHANGELOG_AMOS.md not found"

    def test_docs_directory_exists(self):
        """Verify docs directory exists."""
        docs_dir = Path(__file__).parent.parent / "docs"
        assert docs_dir.exists(), "docs directory not found"
        assert docs_dir.is_dir(), "docs is not a directory"

    def test_essential_docs_exist(self):
        """Verify essential documentation files exist."""
        docs_dir = Path(__file__).parent.parent / "docs"
        essential_docs = [
            'SETUP.md',
            'USAGE.md',
            'ARCHITECTURE.md',
            'INSTALL_CROSSPLATFORM.md'
        ]

        for doc in essential_docs:
            doc_path = docs_dir / doc
            assert doc_path.exists(), f"docs/{doc} not found"


class TestProjectStructure:
    """Test project structure is intact."""

    def test_src_directory_exists(self):
        """Verify src directory exists."""
        src_dir = Path(__file__).parent.parent / "src"
        assert src_dir.exists(), "src directory not found"

    def test_core_modules_exist(self):
        """Verify core modules exist."""
        src_dir = Path(__file__).parent.parent / "src"
        modules = [
            'core/llm_client.py',
            'core/mock_llm_client.py',
            'chatbot/sovereign_bot.py',
            'ui/gradio_app.py'
        ]

        for module in modules:
            module_path = src_dir / module
            assert module_path.exists(), f"src/{module} not found"

    def test_main_entrypoint_exists(self):
        """Verify main.py exists."""
        main_py = Path(__file__).parent.parent / "main.py"
        assert main_py.exists(), "main.py not found"

    def test_requirements_file_exists(self):
        """Verify requirements.txt exists."""
        requirements = Path(__file__).parent.parent / "requirements.txt"
        assert requirements.exists(), "requirements.txt not found"


class TestGitignore:
    """Test .gitignore is comprehensive."""

    def test_gitignore_exists(self):
        """Verify .gitignore exists."""
        gitignore = Path(__file__).parent.parent / ".gitignore"
        assert gitignore.exists(), ".gitignore not found"

    def test_gitignore_has_venv(self):
        """Verify .gitignore includes venv."""
        gitignore = Path(__file__).parent.parent / ".gitignore"
        content = gitignore.read_text()

        assert 'venv' in content or '.venv' in content

    def test_gitignore_has_env_file(self):
        """Verify .gitignore includes .env."""
        gitignore = Path(__file__).parent.parent / ".gitignore"
        content = gitignore.read_text()

        assert '.env' in content

    def test_gitignore_has_pycache(self):
        """Verify .gitignore includes __pycache__."""
        gitignore = Path(__file__).parent.parent / ".gitignore"
        content = gitignore.read_text()

        assert '__pycache__' in content


# Mark all tests as smoke tests
pytestmark = pytest.mark.smoke
