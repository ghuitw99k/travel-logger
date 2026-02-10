"""
日誌工具模組 (Logger Utility Module)

使用 loguru 提供統一的日誌記錄功能
遵循 5W1H 原則：Who, What, When, Where, Why, How
"""

# 標準庫
import sys
from pathlib import Path

# 第三方套件
from loguru import logger

# 設定日誌目錄
LOG_DIR = Path(__file__).parent.parent / "logs"
LOG_DIR.mkdir(exist_ok=True)

# 移除預設 handler
logger.remove()

# 加入 console handler（彩色輸出）
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
    level="INFO"
)

# 加入 file handler（所有等級）
logger.add(
    LOG_DIR / "travel-logger.log",
    rotation="10 MB",
    retention="7 days",
    encoding="utf-8",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="DEBUG"
)

# 加入 error file handler（只記錄錯誤）
logger.add(
    LOG_DIR / "error.log",
    rotation="10 MB",
    retention="30 days",
    encoding="utf-8",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="ERROR"
)


def get_logger(module_name: str):
    """
    取得指定模組的 logger
    
    Args:
        module_name: 模組名稱
        
    Returns:
        logger instance
    """
    return logger.bind(module=module_name)


# 匯出
__all__ = ["logger", "get_logger"]
