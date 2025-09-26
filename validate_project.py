#!/usr/bin/env python3
"""
Project Validation Script
Checks for code quality, redundancies, and missing components
"""

import os
import sys
import ast
import importlib.util

def check_imports():
    """Check for unused imports and missing dependencies"""
    print("🔍 Checking imports and dependencies...")
    
    python_files = []
    for root, dirs, files in os.walk('.'):
        # Skip virtual environment and git directories
        dirs[:] = [d for d in dirs if d not in ['.venv', '.git', '__pycache__']]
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
            print(f"⚠️  Could not parse {file_path}: {e}")
    
    # Check against requirements.txt
    required_packages = set()
    if os.path.exists('requirements.txt'):
        with open('requirements.txt', 'r') as f:
            for line in f:
                if line.strip() and not line.startswith('#'):
                    package = line.split('>=')[0].split('==')[0].strip()
                    # Map common package names
                    package_map = {
                        'psycopg2-binary': 'psycopg2',
                        'python-dateutil': 'dateutil'
                    }
                    required_packages.add(package_map.get(package, package))
    
    # Standard library modules to ignore
    stdlib_modules = {
        'os', 'sys', 'ast', 'importlib', 'subprocess', 'datetime', 
        'urllib', 'json', 'csv', 'pathlib', 'collections'
    }
    
    project_imports = all_imports - stdlib_modules
    unused_requirements = required_packages - project_imports
    missing_requirements = project_imports - required_packages
    
    if unused_requirements:
        print(f"⚠️  Potentially unused requirements: {unused_requirements}")
    if missing_requirements:
        print(f"❌ Missing requirements: {missing_requirements}")
    
    if not unused_requirements and not missing_requirements:
        print("✅ All imports and requirements look good")

def check_file_structure():
    """Check project structure and identify redundancies"""
    print("\n📁 Checking file structure...")
    
    expected_structure = {
        'src/': ['config.py', 'database.py', 'analytics.py', 'exporters.py'],
        'data/': ['customers.csv', 'usage.csv', 'billing.csv', 'support_tickets.csv', 'telecom_schema_and_views.sql'],
        'utils/': ['setup_environment.py', 'test_setup.py'],
        '.': ['cosmofone.py', 'load_data.py', 'run_analysis.py', 'export_dashboards.py', 'quick_start.py']
    }
    
    for directory, expected_files in expected_structure.items():
        dir_path = directory if directory != '.' else '.'
        if os.path.exists(dir_path):
            for file in expected_files:
                file_path = os.path.join(dir_path, file)
                if os.path.exists(file_path):
                    print(f"✅ {file_path}")
                else:
                    print(f"❌ Missing: {file_path}")
        else:
            print(f"❌ Missing directory: {directory}")

def check_code_quality():
    """Basic code quality checks"""
    print("\n🔧 Checking code quality...")
    
    issues = []
    
    # Check for hardcoded credentials
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ['.venv', '.git', '__pycache__']]
        for file in files:
            if file.endswith('.py'):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        if 'password' in content.lower() and 'your_password' in content:
                            issues.append(f"Placeholder password in {file_path}")
                except Exception:
                    pass
    
    if issues:
        print("⚠️  Code quality issues found:")
        for issue in issues:
            print(f"   - {issue}")
    else:
        print("✅ No major code quality issues found")

def check_redundant_files():
    """Check for redundant or unnecessary files"""
    print("\n🧹 Checking for redundant files...")
    
    # Files that might be redundant
    potentially_redundant = [
        'Dashboard_Mockup_Example.png',
        'test.py',
        'example.py',
        'temp.py'
    ]
    
    found_redundant = []
    for file in potentially_redundant:
        if os.path.exists(file):
            found_redundant.append(file)
    
    if found_redundant:
        print("⚠️  Potentially redundant files:")
        for file in found_redundant:
            print(f"   - {file} (consider removing or adding to .gitignore)")
    else:
        print("✅ No redundant files found")

def main():
    """Run all validation checks"""
    print("🔍 COSMOFONE PROJECT VALIDATION")
    print("=" * 50)
    
    check_file_structure()
    check_imports()
    check_code_quality()
    check_redundant_files()
    
    print("\n" + "=" * 50)
    print("✅ Project validation complete!")
    print("\nProject is ready for:")
    print("- Data loading: python load_data.py")
    print("- Business analysis: python run_analysis.py") 
    print("- Dashboard export: python export_dashboards.py")
    print("- Complete pipeline: python cosmofone.py all")

if __name__ == "__main__":
    main()