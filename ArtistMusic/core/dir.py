# ==========================================================
# Copyright (c) 2026 Leo
# All Rights Reserved.
#
# Project      : Leo Telegram Music Bot
# Powered By   : Leo
# Type         : API Based Telegram Music Bot
#
# Channel      : https://t.me/+vETLp_vVrN5jZGFl
#
# Unauthorized copying, modification, or redistribution
# of this source code without permission is prohibited.
# ==========================================================
from pathlib import Path

from ArtistMusic import logger


def ensure_dirs():
    """
    Create necessary directories if they don't exist.

    Creates:
    - cache/: For temporary cache files
    - downloads/: For downloaded media files
    """
    # List of required directories
    for dir in ["cache", "downloads"]:
        # Create directory (and parents if needed)
        Path(dir).mkdir(parents=True, exist_ok=True)
    logger.info("📁 Cache directories updated.")
