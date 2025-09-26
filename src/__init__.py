"""
Cosmofone Data Operations package
Provides convenient imports and package metadata.
"""

__all__ = ["config", "database", "analytics", "exporters"]
__version__ = "0.1.0"

# Re-export commonly used classes for convenience
from .config import Config
from .database import DatabaseManager