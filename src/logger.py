#!/usr/bin/env python3
"""
Unified logging and output formatting for Cosmofone
"""

import logging
import sys
from datetime import datetime
from pathlib import Path

class CosmofoneLogger:
    """Centralized logging with consistent formatting"""

    # Emoji constants for consistent styling
    EMOJIS = {
        'rocket': '🚀',
        'check': '✅', 
        'error': '❌',
        'warning': '⚠️',
        'info': 'ℹ️',
        'clean': '🧹',
        'load': '📥',
        'analyze': '🔍',
        'export': '📊',
        'database': '📡',
        'setup': '🏗️',
        'test': '🧪',
        'validate': '🔍',
        'celebrate': '🎉',
        'target': '🎯',
        'lightbulb': '💡',
        'gear': '⚙️',
        'folder': '📁',
        'chart': '📈',
        'money': '💰',
        'users': '👥',
        'ticket': '🎫'
    }

    def __init__(self, name="cosmofone", log_level="INFO", log_file=None):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(getattr(logging, log_level.upper()))

        # Clear existing handlers
        self.logger.handlers.clear()

        # Console handler with custom formatting
        console_handler = logging.StreamHandler(sys.stdout)
        console_formatter = logging.Formatter('%(message)s')
        console_handler.setFormatter(console_formatter)
        self.logger.addHandler(console_handler)

        # File handler if specified
        if log_file:
            Path(log_file).parent.mkdir(parents=True, exist_ok=True)
            file_handler = logging.FileHandler(log_file)
            file_formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            file_handler.setFormatter(file_formatter)
            self.logger.addHandler(file_handler)

    def _format_message(self, emoji_key, message, color=None):
        """Format message with consistent styling"""
        emoji = self.EMOJIS.get(emoji_key, '')
        if emoji:
            return f"{emoji} {message}"
        return message

    def header(self, title, width=50):
        """Print formatted header"""
        self.logger.info(self._format_message('rocket', title.upper()))
        self.logger.info("=" * width)

    def subheader(self, title, emoji_key='info'):
        """Print formatted subheader"""
        self.logger.info(f"\n{self._format_message(emoji_key, title)}")

    def success(self, message, emoji_key='check'):
        """Print success message"""
        self.logger.info(self._format_message(emoji_key, message))

    def error(self, message, emoji_key='error'):
        """Print error message"""
        self.logger.error(self._format_message(emoji_key, message))

    def warning(self, message, emoji_key='warning'):
        """Print warning message"""
        self.logger.warning(self._format_message(emoji_key, message))

    def info(self, message, emoji_key=None):
        """Print info message"""
        if emoji_key:
            message = self._format_message(emoji_key, message)
        self.logger.info(message)

    def step(self, step_name, emoji_key='target'):
        """Print pipeline step"""
        self.logger.info(f"\n{self._format_message(emoji_key, f'{step_name}...')}")

    def tip(self, message):
        """Print helpful tip"""
        self.logger.info(self._format_message('lightbulb', f"TIP: {message}"))

    def separator(self, char="=", length=50):
        """Print separator line"""
        self.logger.info(char * length)

    def celebrate(self, message):
        """Print celebration message"""
        self.logger.info(self._format_message('celebrate', message))

    def metric(self, label, value, emoji_key=None):
        """Print formatted metric"""
        if emoji_key:
            label = f"{self.EMOJIS.get(emoji_key, '')} {label}"
        self.logger.info(f"{label}: {value}")

    def progress(self, current, total, description=""):
        """Simple progress indicator"""
        percentage = (current / total) * 100 if total > 0 else 0
        bar_length = 30
        filled_length = int(bar_length * current // total) if total > 0 else 0
        bar = '█' * filled_length + '░' * (bar_length - filled_length)

        msg = f"[{bar}] {percentage:.1f}% ({current}/{total})"
        if description:
            msg += f" - {description}"

        # Use \r to overwrite the same line
        print(f"\r{msg}", end="", flush=True)

        # Print newline when complete
        if current >= total:
            print()

# Global logger instance
_logger = None

def get_logger(name="cosmofone", log_level="INFO", log_file=None):
    """Get or create global logger instance"""
    global _logger
    if _logger is None:
        # Create logs directory if logging to file
        if log_file is None:
            log_file = "logs/cosmofone.log"
        _logger = CosmofoneLogger(name, log_level, log_file)
    return _logger

def setup_logging(log_level="INFO", log_file="logs/cosmofone.log", console_only=False):
    """Setup global logging configuration"""
    global _logger
    if console_only:
        log_file = None
    _logger = CosmofoneLogger("cosmofone", log_level, log_file)
    return _logger
