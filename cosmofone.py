#!/usr/bin/env python3
"""
Cosmofone Data Operations - Main Entry Point
Complete telecom data analysis pipeline

Usage:
    python cosmofone.py setup     # Set up environment
    python cosmofone.py test      # Test setup
    python cosmofone.py load      # Load data into database
    python cosmofone.py analyze   # Run business analysis
    python cosmofone.py export    # Export dashboard data
    python cosmofone.py all       # Run complete pipeline
"""

import sys
import os
import subprocess

def run_setup():
    """Run environment setup"""
    print("🚀 Running environment setup...")
    return subprocess.call([sys.executable, "utils/setup_environment.py"])

def run_test():
    """Run setup verification"""
    print("🧪 Running setup tests...")
    return subprocess.call([sys.executable, "utils/test_setup.py"])

def clean_data():
    """Cleaning data in database"""
    print("Cleaning data...")
    return subprocess.call([sys.executable, "clean_data.py"])

def run_load():
    """Load data into database"""
    print("📥 Loading data...")
    return subprocess.call([sys.executable, "load_data.py"])

def run_analyze():
    """Run business analysis"""
    print("🔍 Running analysis...")
    return subprocess.call([sys.executable, "run_analysis.py"])

def run_export():
    """Export dashboard data"""
    print("📊 Exporting dashboards...")
    return subprocess.call([sys.executable, "export_dashboards.py"])

def run_all():
    """Run complete pipeline"""
    print("🎯 Running complete Cosmofone pipeline...")
    print("=" * 50)
    
    steps = [
        ("Testing setup", run_test),
        ("Cleaning data", clean_data),
        ("Loading data", run_load),
        ("Running analysis", run_analyze),
        ("Exporting dashboards", run_export)
    ]
    
    for step_name, step_func in steps:
        print(f"\n📋 {step_name}...")
        if step_func() != 0:
            print(f"❌ {step_name} failed!")
            return 1
        print(f"✅ {step_name} completed")
    
    print("\n" + "=" * 50)
    print("🎉 Complete pipeline finished successfully!")
    print("\nResults available in:")
    print("- Console output (analysis results)")
    print("- exports/ directory (dashboard CSV files)")
    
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