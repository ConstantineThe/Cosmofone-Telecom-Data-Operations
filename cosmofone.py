#!/usr/bin/env python3
"""
Cosmofone Data Operations - Main Entry Point
Complete telecom data analysis pipeline

Usage:
    python cosmofone.py setup     # Set up environment
    python cosmofone.py test      # Test setup
    python cosmofone.py validate  # Validate project setup
    python cosmofone.py clean     # Clean data files
    python cosmofone.py load      # Load data into database
    python cosmofone.py analyze   # Run business analysis
    python cosmofone.py export    # Export dashboard data
    python cosmofone.py all       # Run complete pipeline
"""

import sys
import os
import subprocess
from src.config import Config
from src.logger import setup_logging, get_logger
from src.data_cleaner import DataCleaner
from src.data_loader import DataLoader
from src.analyzer import Analyzer
from src.dashboard_exporter import DashboardExportManager
from src.validators import ProjectValidator

# Setup logging at module level
setup_logging(
    log_level=Config.LOG_LEVEL,
    log_file=Config.LOG_FILE,
    console_only=Config.CONSOLE_ONLY
)
logger = get_logger()

def run_setup():
    """Run environment setup"""
    print("🚀 Running environment setup...")
    return subprocess.call([sys.executable, "utils/setup_environment.py"])

def run_test():
    """Run setup verification"""
    print("🧪 Running setup tests...")
    return subprocess.call([sys.executable, "utils/test_setup.py"])

def clean_data():
    """Clean data files"""
    cleaner = DataCleaner()
    return 0 if cleaner.clean_all() else 1

def run_load():
    """Load data into database"""
    loader = DataLoader()
    return 0 if loader.load_all() else 1

def run_analyze():
    """Run business analysis"""
    analyzer = Analyzer()
    return 0 if analyzer.run_analysis() else 1

def run_export():
    """Export dashboard data"""
    exporter = DashboardExportManager()
    return 0 if exporter.export_all() else 1

def run_validate():
    """Validate project setup and configuration"""
    validator = ProjectValidator()
    return 0 if validator.validate_all() else 1

def run_all():
    """Run complete pipeline"""
    logger.header("COMPLETE COSMOFONE PIPELINE", width=50)

    steps = [
        ("Validating project", run_validate, 'validate'),
        ("Testing setup", run_test, 'test'),
        ("Cleaning data", clean_data, 'clean'),
        ("Loading data", run_load, 'load'),
        ("Running analysis", run_analyze, 'analyze'),
        ("Exporting dashboards", run_export, 'export')
    ]

    total_steps = len(steps)
    for i, (step_name, step_func, emoji_key) in enumerate(steps, 1):
        logger.step(f"Step {i}/{total_steps}: {step_name}", emoji_key)
        if step_func() != 0:
            logger.error(f"{step_name} failed!")
            if step_name == "Loading data":
                logger.subheader("Troubleshooting tips", 'lightbulb')
                logger.info("   - Ensure PostgreSQL is running and reachable on port 5432")
                logger.info("   - Set DB credentials in environment or .env file")
                logger.info("   - If using cloud Postgres, you may need SSL (?sslmode=require)")
            return 1
        logger.success(f"{step_name} completed")

    logger.separator()
    logger.celebrate("Complete pipeline finished successfully!")
    logger.subheader("Results available in", 'target')
    logger.info("- Console output (analysis results)")
    logger.info("- exports/ directory (dashboard CSV files)")
    logger.info(f"- logs/ directory (detailed logs)")
    
    return 0

def show_help():
    """Show usage help"""
    print(__doc__)

def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        show_help()
        return 1
    
    command = sys.argv[1].lower()
    
    commands = {
        'setup': run_setup,
        'test': run_test,
        'validate': run_validate,
        'clean': clean_data,
        'load': run_load,
        'analyze': run_analyze,
        'export': run_export,
        'all': run_all,
        'help': show_help,
        '--help': show_help,
        '-h': show_help
    }
    
    if command in commands:
        return commands[command]()
    else:
        print(f"❌ Unknown command: {command}")
        show_help()
        return 1

if __name__ == "__main__":
    sys.exit(main())