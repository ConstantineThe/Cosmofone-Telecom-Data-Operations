#!/usr/bin/env python3
"""
Project validation functionality for Cosmofone
"""

import os
import ast
from .config import Config
from .logger import get_logger

class ProjectValidator:
    """Handle project validation operations"""

    def __init__(self):
        self.issues = []
        self.warnings = []
        self.logger = get_logger()

    def check_file_structure(self):
        """Check project structure and identify missing components"""
        self.logger.subheader("Checking file structure", 'folder')

        expected_structure = {
            'src/': ['config.py', 'database.py', 'analytics.py', 'exporters.py', 
                    'data_cleaner.py', 'data_loader.py', 'analyzer.py', 'dashboard_exporter.py'],
            'data/': ['customers.csv', 'usage.csv', 'billing.csv', 'support_tickets.csv', 
                     'telecom_schema_and_views.sql'],
            'utils/': ['setup_environment.py', 'test_setup.py'],
            '.': ['cosmofone.py', 'quick_start.py', 'requirements.txt', '.env.example']
        }

        missing_files = []
        for directory, expected_files in expected_structure.items():
            dir_path = directory if directory != '.' else '.'
            if os.path.exists(dir_path):
                for file in expected_files:
                    file_path = os.path.join(dir_path, file)
                    if os.path.exists(file_path):
                        self.logger.success(file_path, 'check')
                    else:
                        self.logger.error(f"Missing: {file_path}")
                        missing_files.append(file_path)
            else:
                self.logger.error(f"Missing directory: {directory}")
                missing_files.append(directory)

        if missing_files:
            self.issues.extend(missing_files)

        return len(missing_files) == 0

    def check_imports(self):
        """Check for unused imports and missing dependencies"""
        self.logger.subheader("Checking imports and dependencies", 'gear')

        python_files = []
        for root, dirs, files in os.walk('.'):
            # Skip virtual environment and git directories
            dirs[:] = [d for d in dirs if d not in ['.venv', '.git', '__pycache__', '.idea']]
            for file in files:
                if file.endswith('.py'):
                    python_files.append(os.path.join(root, file))

        all_imports = set()
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    tree = ast.parse(f.read())

                for node in ast.walk(tree):
                    if isinstance(node, ast.Import):
                        for alias in node.names:
                            all_imports.add(alias.name.split('.')[0])
                    elif isinstance(node, ast.ImportFrom):
                        if node.module:
                            all_imports.add(node.module.split('.')[0])
            except Exception as e:
                self.warnings.append(f"Could not parse {file_path}: {e}")

        # Check against requirements.txt
        required_packages = set()
        if os.path.exists('requirements.txt'):
            with open('requirements.txt', 'r') as f:
                for line in f:
                    if line.strip() and not line.startswith('#'):
                        package = line.split('>=')[0].split('==')[0].strip()
                        # Map common package names (requirements name -> import name)
                        package_map = {
                            'psycopg2-binary': 'psycopg2',
                            'python-dateutil': 'dateutil',
                            'python-dotenv': 'dotenv'
                        }
                        required_packages.add(package_map.get(package, package))

        # Standard library modules to ignore
        stdlib_modules = {
            'os', 'sys', 'ast', 'importlib', 'subprocess', 'datetime',
            'urllib', 'json', 'csv', 'pathlib', 'collections', 'logging'
        }

        # Internal project modules to ignore (from src package)
        internal_modules = { 'src' }
        src_dir = os.path.join('.', 'src')
        if os.path.isdir(src_dir):
            for fname in os.listdir(src_dir):
                if fname.endswith('.py') and fname != '__init__.py':
                    internal_modules.add(fname[:-3])
                # If there are subpackages, add their top-level names too
                full_path = os.path.join(src_dir, fname)
                if os.path.isdir(full_path) and os.path.exists(os.path.join(full_path, '__init__.py')):
                    internal_modules.add(fname)

        project_imports = (all_imports - stdlib_modules) - internal_modules
        unused_requirements = required_packages - project_imports
        missing_requirements = project_imports - required_packages

        if unused_requirements:
            self.warnings.append(f"Potentially unused requirements: {unused_requirements}")
        if missing_requirements:
            self.issues.append(f"Missing requirements: {missing_requirements}")

        if not unused_requirements and not missing_requirements:
            print("✅ All imports and requirements look good")
            return True

        return len(missing_requirements) == 0

    def check_configuration(self):
        """Check configuration and environment setup"""
        print("\n⚙️ Checking configuration...")

        # Check for .env.example
        if not os.path.exists('.env.example'):
            self.issues.append("Missing .env.example file")
            print("❌ Missing .env.example file")
        else:
            print("✅ .env.example found")

        # Check if .env exists
        if not os.path.exists('.env'):
            self.warnings.append("No .env file found - using environment variables")
            print("⚠️  No .env file found - using environment variables")
        else:
            print("✅ .env file found")

        # Try to validate configuration
        try:
            Config.validate_config()
            print("✅ Configuration validation passed")
            return True
        except ValueError as e:
            self.warnings.append(f"Configuration issues: {e}")
            print(f"⚠️  Configuration issues: {e}")
            return False

    def check_data_files(self):
        """Check for required data files"""
        print("\n📊 Checking data files...")

        # Check original data files
        original_files = list(Config.ORIGINAL_CSV_FILES.values())
        cleaned_files = list(Config.CSV_FILES.values())

        missing_original = []
        missing_cleaned = []

        for file in original_files:
            if os.path.exists(file):
                print(f"✅ Original data: {file}")
            else:
                print(f"❌ Missing original: {file}")
                missing_original.append(file)

        for file in cleaned_files:
            if os.path.exists(file):
                print(f"✅ Cleaned data: {file}")
            else:
                print(f"⚠️  Missing cleaned: {file}")
                missing_cleaned.append(file)

        if missing_original:
            self.issues.extend(missing_original)
        if missing_cleaned:
            self.warnings.extend(missing_cleaned)

        return len(missing_original) == 0

    def check_redundant_files(self):
        """Check for redundant or unnecessary files"""
        print("\n🧹 Checking for redundant files...")

        # Files that might be redundant
        potentially_redundant = [
            'Dashboard_Mockup_Example.png',
            'test.py',
            'example.py',
            'temp.py',
            'load_data.py',  # Should be removed by now
            'run_analysis.py',  # Should be removed by now
            'export_dashboards.py',  # Should be removed by now
            'clean_data.py'  # Should be removed by now
        ]

        found_redundant = []
        for file in potentially_redundant:
            if os.path.exists(file):
                found_redundant.append(file)

        if found_redundant:
            self.warnings.extend([f"Potentially redundant file: {f}" for f in found_redundant])
            print("⚠️  Potentially redundant files:")
            for file in found_redundant:
                print(f"   - {file} (consider removing)")
        else:
            print("✅ No redundant files found")

        return True

    def validate_all(self):
        """Run all validation checks"""
        print("🔍 COSMOFONE PROJECT VALIDATION")
        print("=" * 50)

        self.issues = []
        self.warnings = []

        checks = [
            ("File Structure", self.check_file_structure),
            ("Configuration", self.check_configuration),
            ("Data Files", self.check_data_files),
            ("Imports & Dependencies", self.check_imports),
            ("Redundant Files", self.check_redundant_files)
        ]

        all_passed = True
        for check_name, check_func in checks:
            try:
                result = check_func()
                if not result:
                    all_passed = False
            except Exception as e:
                self.issues.append(f"{check_name} check failed: {e}")
                all_passed = False

        # Print summary
        print("\n" + "=" * 50)

        if self.issues:
            print("❌ CRITICAL ISSUES FOUND:")
            for issue in self.issues:
                print(f"   - {issue}")

        if self.warnings:
            print("\n⚠️  WARNINGS:")
            for warning in self.warnings:
                print(f"   - {warning}")

        if not self.issues and not self.warnings:
            print("✅ Project validation passed with no issues!")
        elif not self.issues:
            print("✅ Project validation passed with warnings only")
        else:
            print("❌ Project validation failed - please address critical issues")

        print(f"\nValidation Summary:")
        print(f"- Critical Issues: {len(self.issues)}")
        print(f"- Warnings: {len(self.warnings)}")

        if all_passed and not self.issues:
            print("\n🎯 Project is ready for:")
            print("- Data cleaning: python cosmofone.py clean")
            print("- Data loading: python cosmofone.py load")
            print("- Business analysis: python cosmofone.py analyze")
            print("- Dashboard export: python cosmofone.py export")
            print("- Complete pipeline: python cosmofone.py all")

        return all_passed and len(self.issues) == 0
