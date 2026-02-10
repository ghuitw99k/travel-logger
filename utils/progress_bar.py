"""
進度條工具模組 (Progress Bar Utility)

提供固定一行更新的進度條功能
適用於檔案上傳、資料處理等場景
"""

# 標準庫
import sys


def progress_bar(current: int, total: int, prefix: str = '處理中', length: int = 30, fill: str = '█'):
    """
    顯示固定一行更新的進度條
    
    Args:
        current: 目前進度
        total: 總數
        prefix: 前綴文字
        length: 進度條長度
        fill: 填充字元
    
    Example:
        for i in range(101):
            progress_bar(i, 100, "上傳中")
            time.sleep(0.05)
    """
    percent = f"{100 * (current / total):.1f}"
    filled = int(length * current // total)
    bar = fill * filled + '-' * (length - filled)
    
    sys.stdout.write(f"\r{prefix} |{bar}| {percent}%")
    sys.stdout.flush()
    
    if current == total:
        print()  # 完成後換行


# 匯出
__all__ = ["progress_bar"]
