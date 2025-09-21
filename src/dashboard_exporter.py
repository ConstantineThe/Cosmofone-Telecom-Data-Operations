#!/usr/bin/env python3
"""
Dashboard export functionality for Cosmofone project
"""

from .exporters import DashboardExporter
from .database import DatabaseManager
from .config import Config
from .logger import get_logger

class DashboardExportManager:
    """Handle dashboard export operations"""

    def __init__(self):
        self.db = DatabaseManager()
        self.exporter = None
        self.logger = get_logger()

    def export_all(self):
        """Export all dashboard data"""
        self.logger.header("COSMOFONE DASHBOARD EXPORTER", width=45)

        try:
            # Validate configuration first
            Config.validate_config()

            # Initialize exporter
            self.logger.step("Connecting to database", 'database')
            if not self.db.connect():
                self.logger.error("Cannot connect to database")
                return False

            self.logger.step("Initializing exporter", 'export')
            self.exporter = DashboardExporter(self.db)

            # Export all dashboard data
            self.logger.step("Exporting dashboard data", 'export')
            self.exporter.export_all()

            self.logger.celebrate("Dashboard export completed successfully!")
            self.logger.tip(f"Dashboard files saved to '{Config.EXPORT_DIR}/' directory")
            return True

        except Exception as e:
            self.logger.error(f"Export failed: {e}")
            return False
        finally:
            if self.db:
                self.db.close()
