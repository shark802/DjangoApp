#!/usr/bin/env python
"""
Django User Management System Setup Script
This script helps set up the project for first-time users.
"""

import os
import sys
import subprocess
import django
from django.core.management import execute_from_command_line

def run_command(command, description):
    """Run a command and handle errors."""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error during {description}:")
        print(f"   Command: {command}")
        print(f"   Error: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible."""
    print("🐍 Checking Python version...")
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        print(f"   Current version: {sys.version}")
        return False
    print(f"✅ Python {sys.version.split()[0]} is compatible!")
    return True

def install_requirements():
    """Install required packages."""
    print("\n📦 Installing requirements...")
    if not os.path.exists('requirements.txt'):
        print("❌ requirements.txt not found!")
        return False
    
    return run_command("pip install -r requirements.txt", "Installing requirements")

def setup_database():
    """Set up the database."""
    print("\n🗄️ Setting up database...")
    
    # Make migrations
    if not run_command("python manage.py makemigrations", "Creating migrations"):
        return False
    
    # Apply migrations
    if not run_command("python manage.py migrate", "Applying migrations"):
        return False
    
    print("✅ Database setup completed!")
    return True

def create_superuser():
    """Create a superuser for admin access."""
    print("\n👤 Creating superuser...")
    print("   You'll need to provide username, email, and password.")
    
    try:
        execute_from_command_line(['manage.py', 'createsuperuser'])
        print("✅ Superuser created successfully!")
        return True
    except Exception as e:
        print(f"❌ Error creating superuser: {e}")
        return False

def main():
    """Main setup function."""
    print("🚀 Django User Management System Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        print("\n❌ Setup failed during requirements installation!")
        sys.exit(1)
    
    # Setup database
    if not setup_database():
        print("\n❌ Setup failed during database setup!")
        sys.exit(1)
    
    # Create superuser
    create_superuser()
    
    print("\n🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Update MySQL settings in user_management_system/settings.py")
    print("2. Run: python manage.py runserver")
    print("3. Open: http://127.0.0.1:8000/")
    print("4. Admin panel: http://127.0.0.1:8000/admin/")

if __name__ == "__main__":
    main()
