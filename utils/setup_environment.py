#!/usr/bin/env python3
"""
Environment setup script for Cosmofone project
"""

import os
import subprocess
import sys

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required. Current version:", sys.version)
        return False
    print("✅ Python version check passed")
    return True

def install_requirements():
    """Install Python requirements"""
    try:
        # Change to parent directory to find requirements.txt
        parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        requirements_path = os.path.join(parent_dir, "requirements.txt")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", requirements_path])
        print("✅ Python packages installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install Python packages")
        return False

def create_directories():
    """Create necessary directories"""
    # Create directories in parent directory (project root)
    parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    directories = ['exports', 'logs', 'backups']
    
    for directory in directories:
        dir_path = os.path.join(parent_dir, directory)
        os.makedirs(dir_path, exist_ok=True)
        print(f"✅ Created directory: {directory}")

def create_env_file():
    """Create .env file template"""
    env_content = """# Cosmofone Database Configuration
DB_HOST=localhost
DB_PORT=5432
DB_NAME=cosmofone_db
DB_USER=cosmofone_user
DB_PASSWORD=your_password_here

# Optional: Set to 'development' or 'production'
ENVIRONMENT=development
"""
    
    # Create .env in parent directory (project root)
    parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    env_path = os.path.join(parent_dir, '.env')
    
    if not os.path.exists(env_path):
        with open(env_path, 'w') as f:
            f.write(env_content)
        print("✅ Created .env file template")
        print("⚠️  Please update .env with your actual database credentials")
    else:
        print("ℹ️  .env file already exists")

def create_database_setup_script():
    """Create PostgreSQL setup script"""
    sql_content = """-- PostgreSQL Database Setup for Cosmofone
-- Run these commands in your PostgreSQL client (psql, pgAdmin, etc.)

-- Create database
CREATE DATABASE cosmofone_db;

-- Create user
CREATE USER cosmofone_user WITH PASSWORD 'your_password_here';

-- Grant privileges
GRANT ALL PRIVILEGES ON DATABASE cosmofone_db TO cosmofone_user;

-- Connect to the database and grant schema privileges
\\c cosmofone_db;
GRANT ALL ON SCHEMA public TO cosmofone_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO cosmofone_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO cosmofone_user;

-- Verify connection
SELECT current_database(), current_user;
"""
    
    with open('utils/setup_database.sql', 'w') as f:
        f.write(sql_content)
    print("✅ Created database setup script: utils/setup_database.sql")

def main():
    """Run complete environment setup"""
    print("🚀 Setting up Cosmofone Data Operations environment...")
    print("=" * 60)
    
    if not check_python_version():
        return False
    
    if not install_requirements():
        return False
    
    create_directories()
    create_env_file()
    create_database_setup_script()
    
    print("\n" + "=" * 60)
    print("🎉 Environment setup complete!")
    print("\nNext steps:")
    print("1. Install PostgreSQL if not already installed")
    print("2. Run the SQL commands in utils/setup_database.sql")
    print("3. Update .env file with your PostgreSQL credentials")
    print("4. Test setup: python utils/test_setup.py")
    print("5. Load data: python cosmofone.py load")
    
    return True

if __name__ == "__main__":
    main()