########################################################
# config.py
# Author: Caleb Baldwin
#
# Loads virtual environment parameters for database
########################################################

# Imports
import os
from dotenv import load_dotenv

# Load and set database variables
load_dotenv()

# Initialize environment variables for login
class Config:
    MONGO_USER = os.getenv("MONGO_USER", "aacuser")
    MONGO_PASS = os.getenv("MONGO_PASS", "test_user")
    MONGO_HOST = os.getenv("MONGO_HOST", "localhost")
    MONGO_PORT = int(os.getenv("MONGO_PORT", 27017))
    MONGO_DB = os.getenv("MONGO_DB", "aac")
    MONGO_COL = os.getenv("MONGO_COL", "animals")