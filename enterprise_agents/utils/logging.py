
from loguru import logger

def get_logger(name: str = "enterprise-agents"):
    return logger.bind(component=name)
