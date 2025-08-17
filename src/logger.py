import logging
import os
from datetime import datetime

# Create unique log file name
LOG_FILE = f"{datetime.now().strftime('%m_%d_%y_%H_%M_%S')}.log"

# Logs directory
logs_path = os.path.join(os.getcwd(), "logs")
os.makedirs(logs_path, exist_ok=True)

# Full log file path
LOG_FILE_PATH = os.path.join(logs_path, LOG_FILE)

# Logging configuration
logging.basicConfig(
    filename=LOG_FILE_PATH,
    format="[ %(asctime)s ] %(filename)s:%(lineno)d - %(levelname)s - %(message)s",
    level=logging.INFO,
)

# Add console handler so logs also appear on screen
console = logging.StreamHandler()
console.setLevel(logging.INFO)
formatter = logging.Formatter("[ %(asctime)s ] %(filename)s:%(lineno)d - %(levelname)s - %(message)s")
console.setFormatter(formatter)
logging.getLogger().addHandler(console)





