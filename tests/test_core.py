"""
Tests for core functionality.
"""

import pytest
from unittest.mock import patch
from io import StringIO

from cli_project.core import CLIApp


class TestCLIApp:
    """Test cases for CLIApp class."""
    
    def test_init_default(self):
        """Test default initialization."""
        app = CLIApp()
        assert not app.verbose
    
    def test_init_verbose(self):
        """Test verbose initialization."""
        app = CLIApp(verbose=True)
        assert app.verbose
    
    @patch('sys.stdout', new_callable=StringIO)
    def test_hello_default(self, mock_stdout):
        """Test hello method with default behavior."""
        app = CLIApp()
        app.hello("World")
        output = mock_stdout.getvalue()
        assert "Hello, World!" in output
    
    @patch('sys.stdout', new_callable=StringIO)
    def test_hello_verbose(self, mock_stdout):
        """Test hello method in verbose mode."""
        app = CLIApp(verbose=True)
        app.hello("Alice")
        output = mock_stdout.getvalue()
        assert "Hello, Alice!" in output
        assert "Verbose mode: Greeted 'Alice' successfully" in output
