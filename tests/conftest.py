"""Shared pytest fixtures for the KiteSublime test suite."""

import os
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, MagicMock
import pytest


@pytest.fixture
def temp_dir():
    """Create a temporary directory that gets cleaned up after test."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path)


@pytest.fixture
def temp_file():
    """Create a temporary file that gets cleaned up after test."""
    fd, temp_path = tempfile.mkstemp()
    os.close(fd)
    yield Path(temp_path)
    os.unlink(temp_path)


@pytest.fixture
def mock_sublime():
    """Mock sublime module for testing."""
    mock = Mock()
    mock.version.return_value = "4000"
    mock.platform.return_value = "linux"
    mock.arch.return_value = "x64"
    mock.ENCODED_POSITION = 1
    mock.LITERAL = 2
    mock.IGNORECASE = 4
    mock.CLASS_WORD_START = 8
    mock.CLASS_WORD_END = 16
    mock.CLASS_PUNCTUATION_START = 32
    mock.CLASS_PUNCTUATION_END = 64
    mock.CLASS_SUB_WORD_START = 128
    mock.CLASS_SUB_WORD_END = 256
    mock.CLASS_LINE_START = 512
    mock.CLASS_LINE_END = 1024
    mock.CLASS_EMPTY_LINE = 2048
    return mock


@pytest.fixture
def mock_sublime_plugin():
    """Mock sublime_plugin module for testing."""
    mock = Mock()
    
    # Mock base plugin classes
    mock.ApplicationCommand = Mock
    mock.WindowCommand = Mock  
    mock.TextCommand = Mock
    mock.EventListener = Mock
    
    return mock


@pytest.fixture
def mock_view():
    """Mock Sublime Text view object."""
    mock = Mock()
    mock.file_name.return_value = "/path/to/file.py"
    mock.scope_name.return_value = "source.python"
    mock.size.return_value = 1000
    mock.substr.return_value = "sample text"
    mock.window.return_value = Mock()
    mock.settings.return_value = Mock()
    return mock


@pytest.fixture
def mock_window():
    """Mock Sublime Text window object."""
    mock = Mock()
    mock.active_view.return_value = Mock()
    mock.views.return_value = []
    mock.project_data.return_value = {}
    mock.project_file_name.return_value = None
    return mock


@pytest.fixture
def mock_settings():
    """Mock Sublime Text settings object."""
    mock = Mock()
    mock.get.return_value = None
    mock.set.return_value = None
    mock.has.return_value = False
    return mock


@pytest.fixture
def sample_python_code():
    """Sample Python code for testing."""
    return '''def hello_world():
    """A simple hello world function."""
    print("Hello, World!")
    return "Hello, World!"


class TestClass:
    """A simple test class."""
    
    def __init__(self, name):
        self.name = name
    
    def greet(self):
        return f"Hello, {self.name}!"
'''


@pytest.fixture
def kite_response_mock():
    """Mock response from Kite API."""
    return {
        "completions": [
            {
                "display": "function_name",
                "insert": "function_name()",
                "hint": "A sample function"
            }
        ],
        "signatures": [
            {
                "name": "function_name",
                "parameters": [{"name": "param1", "type": "str"}]
            }
        ]
    }


@pytest.fixture
def mock_http_response():
    """Mock HTTP response object."""
    mock = Mock()
    mock.status_code = 200
    mock.json.return_value = {"status": "success"}
    mock.text = "Success"
    mock.headers = {"Content-Type": "application/json"}
    return mock


@pytest.fixture(autouse=True)
def reset_mocks():
    """Reset all mocks before each test."""
    yield
    # Any cleanup code can go here


@pytest.fixture
def mock_kite_settings():
    """Mock Kite settings configuration."""
    return {
        "kite_enabled": True,
        "kite_verbose": False,
        "kite_max_file_size": 1000000,
        "kite_timeout": 5.0,
        "kite_polling_interval": 0.5
    }


@pytest.fixture
def mock_platform_info():
    """Mock platform information."""
    return {
        "system": "Linux",
        "release": "5.4.0",
        "version": "Ubuntu 20.04",
        "machine": "x86_64",
        "python_version": "3.8.10"
    }