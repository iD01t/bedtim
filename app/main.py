"""
Main entry point for Bedtime Story Maker
"""

import sys
import os

# Add app directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.ui import BedtimeStoryApp

def main():
    """Main application entry point"""
    app = BedtimeStoryApp()
    app.run()

if __name__ == "__main__":
    main()
