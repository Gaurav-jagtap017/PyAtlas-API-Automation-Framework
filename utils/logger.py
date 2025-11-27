import logging
from datetime import datetime
import os

# Create logs directory if not exists
log_dir = "logs"
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

# Log file name with timestamp
log_file = os.path.join(log_dir, f"test_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")

# Logger setup
logging.basicConfig(
    filename=log_file,
    filemode="w",
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

logger = logging.getLogger()