"""
Core application logic.
"""

import logging
from typing import Any


class CLIApp:
    """Main application class."""
    
    def __init__(self, verbose: bool = False):
        """Initialize the CLI application."""
        self.verbose = verbose
        self._setup_logging()
    
    def _setup_logging(self) -> None:
        """Set up logging configuration."""
        level = logging.DEBUG if self.verbose else logging.INFO
        logging.basicConfig(
            level=level,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
    
    def hello(self, name: str) -> None:
        """Say hello to someone."""
        self.logger.debug(f"Greeting {name}")
        print(f"Hello, {name}!")
        
        if self.verbose:
            print(f"Verbose mode: Greeted '{name}' successfully")
