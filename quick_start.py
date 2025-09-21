#!/usr/bin/env python3
"""
Cosmofone Quick Start - For Business Users
Simple wrapper that runs basic analysis pipeline
"""

import os
import sys
import subprocess

def main():
    """Run quick analysis pipeline"""
    print("🚀 COSMOFONE QUICK START")
    print("=" * 30)
    print("Running basic analysis pipeline...")
    print()

    # Run the basic pipeline: clean -> load -> analyze
    commands = [
        ("clean", "Cleaning data files"),
        ("load", "Loading data into database"), 
        ("analyze", "Running business analysis")
    ]

    for cmd, description in commands:
        print(f"📋 {description}...")
        result = subprocess.call([sys.executable, "cosmofone.py", cmd])
        if result != 0:
            print(f"❌ Failed at: {description}")
            print(f"\n💡 Try running manually: python cosmofone.py {cmd}")
            return result
        print(f"✅ {description} completed")
        print()

    print("🎉 Quick start completed!")
    print("\n🎯 Next Steps:")
    print("- For dashboard exports: python cosmofone.py export")
    print("- For full pipeline: python cosmofone.py all")
    print("- For help: python cosmofone.py help")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())