"""
配置檔讀取背景服務 (Configuration Service)

使用單例模式管理設定快取，每 10 分鐘自動重新載入
遵循規範：configs/ 資料夾統一存放配置檔
"""

# 標準庫
import json
import threading
import time
from pathlib import Path
from typing import Any, Dict, Optional

# 第三方套件
from loguru import logger


class ConfigService:
    """配置檔背景服務（單例模式）"""
    
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if not hasattr(self, '_initialized'):
            self._configs: Dict[str, Any] = {}
            self._config_dir = Path(__file__).parent.parent / "configs"
            self._config_dir.mkdir(exist_ok=True)
            self._last_reload_time = None
            self._reload_interval = 600  # 10 分鐘
            self._stop_flag = False
            self._initialized = True
            
            # 初始載入
            self.reload_configs()
            
            # 啟動背景執行緒
            self._start_background_reload()
    
    def _start_background_reload(self):
        """啟動背景定時重新載入執行緒"""
        def _reload_loop():
            while not self._stop_flag:
                time.sleep(self._reload_interval)
                if not self._stop_flag:
                    self.reload_configs()
        
        thread = threading.Thread(target=_reload_loop, daemon=True)
        thread.start()
        logger.info(
            "ConfigService 背景重新載入執行緒已啟動，間隔={interval}秒",
            interval=self._reload_interval
        )
    
    def reload_configs(self):
        """重新載入所有配置檔"""
        try:
            config_files = list(self._config_dir.glob("*.json"))
            
            for config_file in config_files:
                key = config_file.stem  # 檔名（不含副檔名）
                
                with open(config_file, 'r', encoding='utf-8') as f:
                    self._configs[key] = json.load(f)
                
                logger.debug(
                    "載入配置檔成功，file={file}，key={key}",
                    file=config_file.name,
                    key=key
                )
            
            self._last_reload_time = time.time()
            
            logger.info(
                "ConfigService 重新載入完成，總數={count}，檔案={files}",
                count=len(config_files),
                files=[f.name for f in config_files]
            )
            
        except Exception as e:
            logger.error(
                "ConfigService 載入配置檔失敗，原因={error}",
                error=str(e)
            )
    
    def get_config(self, key: str, default: Any = None) -> Optional[Any]:
        """
        取得配置值
        
        Args:
            key: 配置檔名稱（不含副檔名）
            default: 預設值
            
        Returns:
            配置內容，若不存在則返回 default
        """
        return self._configs.get(key, default)
    
    def save_config(self, key: str, data: Dict[str, Any]):
        """
        儲存配置並觸發重新載入
        
        Args:
            key: 配置檔名稱
            data: 配置內容
        """
        try:
            config_file = self._config_dir / f"{key}.json"
            
            with open(config_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            logger.info(
                "配置檔儲存成功，key={key}，file={file}",
                key=key,
                file=config_file.name
            )
            
            # 立即重新載入
            self.reload_configs()
            
        except Exception as e:
            logger.error(
                "配置檔儲存失敗，key={key}，原因={error}",
                key=key,
                error=str(e)
            )
            raise
    
    def stop(self):
        """停止背景服務"""
        self._stop_flag = True
        logger.info("ConfigService 背景服務已停止")


# 建立全域實例
config_service = ConfigService()


# 匯出
__all__ = ["config_service", "ConfigService"]
