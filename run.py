"""
旅遊記錄系統啟動腳本 (Travel Logger Application Entry Point)
"""

# 標準庫
import os

# 專案內部
from app import create_app, db
from utils.logger import logger

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        # 確保 uploads 資料夾存在
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        logger.info(
            "啟動 Travel Logger，host={host}，port={port}，debug={debug}",
            host='0.0.0.0',
            port=5000,
            debug=True
        )
    
    app.run(debug=True, host='0.0.0.0', port=5000)
