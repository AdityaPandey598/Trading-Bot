import logging
import sys

def setup_logging() -> logging.Logger:
    """
    Configures and returns the core logger for the trading bot.
    Outputs INFO logs to the console and DEBUG logs to bot.log.
    """
    logger = logging.getLogger("trading_bot")
    
    # Prevent duplicate handlers if setup_logging is called multiple times
    if not logger.handlers:
        logger.setLevel(logging.DEBUG)
        formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

        # Console handler (standard output)
        ch = logging.StreamHandler(sys.stdout)
        ch.setLevel(logging.INFO)
        ch.setFormatter(formatter)

        # File handler (persistent logging)
        fh = logging.FileHandler("bot.log")
        fh.setLevel(logging.DEBUG)
        fh.setFormatter(formatter)

        logger.addHandler(ch)
        logger.addHandler(fh)
        
    return logger
