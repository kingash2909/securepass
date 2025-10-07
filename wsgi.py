"""
WSGI entry point for the SecurePass Password Manager application.
This file is used for production deployment with WSGI servers like Gunicorn.
"""

import os
import sys

# Add the application directory to the Python path
sys.path.insert(0, os.path.dirname(__file__))

from app.app import app

if __name__ == "__main__":
    app.run()