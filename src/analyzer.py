#!/usr/bin/env python3
"""
Analysis functionality for Cosmofone project
"""

from .analytics import CosmofoneAnalytics
from .database import DatabaseManager
from .config import Config
from .logger import get_logger

class Analyzer:
    """Handle business analysis operations"""

    def __init__(self):
        self.db = DatabaseManager()
        self.analytics = None
        self.logger = get_logger()

    def run_analysis(self):
        """Run comprehensive business analysis"""
        self.logger.header("COSMOFONE BUSINESS ANALYSIS", width=50)

        try:
            # Validate configuration first
            Config.validate_config()

            # Initialize analytics engine
            self.logger.step("Connecting to database", 'database')
            if not self.db.connect():
                self.logger.error("Cannot connect to database")
                return False

            self.logger.step("Initializing analytics engine", 'analyze')
            self.analytics = CosmofoneAnalytics(self.db)

            # Generate comprehensive report
            self.logger.step("Generating business report", 'chart')
            results = self.analytics.generate_business_report()

            if results:
                self.logger.celebrate("Business analysis completed successfully!")
                self.logger.tip("Check the detailed output above for insights")
                return True
            else:
                self.logger.warning("Analysis completed with issues")
                return False

        except Exception as e:
            self.logger.error(f"Analysis failed: {e}")
            return False
        finally:
            if self.db:
                self.db.close()
