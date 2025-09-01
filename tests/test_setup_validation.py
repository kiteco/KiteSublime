"""Validation tests to verify testing infrastructure setup."""

import pytest
from pathlib import Path


def test_project_structure_exists():
    """Verify that the basic project structure exists."""
    project_root = Path(__file__).parent.parent
    
    # Check main directories
    assert (project_root / "lib").exists()
    assert (project_root / "tests").exists()
    assert (project_root / "tests" / "unit").exists() 
    assert (project_root / "tests" / "integration").exists()
    
    # Check configuration files
    assert (project_root / "pyproject.toml").exists()


def test_fixtures_available(temp_dir, temp_file, sample_python_code):
    """Verify that pytest fixtures are working correctly."""
    # Test temp_dir fixture
    assert temp_dir.exists()
    assert temp_dir.is_dir()
    
    # Test temp_file fixture  
    assert temp_file.exists()
    assert temp_file.is_file()
    
    # Test sample_python_code fixture
    assert isinstance(sample_python_code, str)
    assert "def hello_world" in sample_python_code
    assert "class TestClass" in sample_python_code


def test_mock_fixtures(mock_sublime, mock_view, mock_settings):
    """Verify that mock fixtures are properly configured."""
    # Test mock_sublime
    assert mock_sublime.version() == "4000"
    assert mock_sublime.platform() == "linux"
    
    # Test mock_view
    assert mock_view.file_name() == "/path/to/file.py"
    assert mock_view.scope_name() == "source.python"
    
    # Test mock_settings
    assert mock_settings.get() is None
    assert mock_settings.has() is False


@pytest.mark.unit
def test_unit_marker():
    """Test that unit marker works."""
    assert True


@pytest.mark.integration  
def test_integration_marker():
    """Test that integration marker works."""
    assert True


@pytest.mark.slow
def test_slow_marker():
    """Test that slow marker works."""
    assert True


def test_basic_python_functionality():
    """Basic test to ensure Python testing works."""
    # Test basic assertions
    assert 1 + 1 == 2
    assert "hello".upper() == "HELLO"
    assert [1, 2, 3][1] == 2
    
    # Test exception handling
    with pytest.raises(ZeroDivisionError):
        _ = 1 / 0