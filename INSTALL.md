# 安裝與啟動指南

## 快速開始

### 1. 安裝依賴套件

```bash
cd travel-logger
pip install -r requirements.txt
```

### 2. 設定資料庫

**方式一：使用 PostgreSQL（推薦）**

```bash
# 安裝 PostgreSQL（如果還沒安裝）
# Ubuntu/Debian
sudo apt-get install postgresql postgresql-contrib

# macOS
brew install postgresql

# 啟動 PostgreSQL 服務
# Ubuntu/Debian
sudo service postgresql start

# macOS
brew services start postgresql

# 建立資料庫
sudo -u postgres psql
CREATE DATABASE travel_logger;
\q
```

**方式二：使用 SQLite（簡單測試用）**

如果只是想快速測試，可以修改 `config.py`：

```python
SQLALCHEMY_DATABASE_URI = 'sqlite:///travel_logger.db'
```

### 3. 設定環境變數

```bash
cp .env.example .env
```

編輯 `.env`：

```env
SECRET_KEY=your-random-secret-key-here
DATABASE_URL=postgresql://postgres:postgres@localhost/travel_logger
```

> 💡 提示：可以用 `python -c "import secrets; print(secrets.token_hex(32))"` 產生 SECRET_KEY

### 4. 初始化資料庫

```bash
# 初始化 Flask-Migrate
flask db init

# 產生遷移腳本
flask db migrate -m "Initial migration"

# 執行遷移
flask db upgrade
```

### 5. 啟動應用

```bash
python run.py
```

開啟瀏覽器訪問：**http://localhost:5000**

---

## 完整安裝範例（Ubuntu/Debian）

```bash
# 1. 安裝 Python 和 PostgreSQL
sudo apt-get update
sudo apt-get install python3 python3-pip python3-venv postgresql postgresql-contrib

# 2. 建立虛擬環境
python3 -m venv venv
source venv/bin/activate

# 3. 安裝套件
cd travel-logger
pip install -r requirements.txt

# 4. 設定資料庫
sudo -u postgres psql -c "CREATE DATABASE travel_logger;"

# 5. 設定環境變數
cp .env.example .env
nano .env  # 編輯設定

# 6. 初始化資料庫
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# 7. 啟動
python run.py
```

---

## 資料庫遷移指令

當你修改 `models.py` 後：

```bash
# 產生新的遷移腳本
flask db migrate -m "描述你的更改"

# 套用遷移
flask db upgrade

# 回退遷移（如果需要）
flask db downgrade
```

---

## 故障排除

### 問題：`ModuleNotFoundError: No module named 'psycopg2'`

**解決方式**：

```bash
# 先安裝系統依賴
sudo apt-get install libpq-dev python3-dev

# 重新安裝 psycopg2-binary
pip install psycopg2-binary
```

### 問題：資料庫連線失敗

**檢查清單**：

1. PostgreSQL 服務是否運行？
   ```bash
   sudo service postgresql status
   ```

2. 資料庫是否已建立？
   ```bash
   sudo -u postgres psql -l
   ```

3. `.env` 中的連線字串是否正確？

### 問題：照片上傳後無法顯示

**解決方式**：

確保 `app/static/uploads/` 資料夾存在且有寫入權限：

```bash
mkdir -p app/static/uploads
chmod 755 app/static/uploads
```

### 問題：地圖不顯示

**原因**：景點沒有座標資料

**解決方式**：新增景點時務必填寫緯度和經度

---

## 生產環境部署

### 使用 Gunicorn

```bash
pip install gunicorn

# 啟動（4 個 worker）
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

### 使用 Nginx 反向代理

Nginx 設定範例：

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static {
        alias /path/to/travel-logger/app/static;
    }
}
```

### 使用 Supervisor 管理程序

Supervisor 設定範例：

```ini
[program:travel-logger]
command=/path/to/venv/bin/gunicorn -w 4 -b 127.0.0.1:5000 run:app
directory=/path/to/travel-logger
user=www-data
autostart=true
autorestart=true
redirect_stderr=true
```

---

## 開發建議

### 啟用 Debug 模式

在 `run.py` 中已經設定為 `debug=True`，會自動重新載入程式碼變更

### 資料庫備份

```bash
# 備份
pg_dump travel_logger > backup.sql

# 還原
psql travel_logger < backup.sql
```

### 查看日誌

應用會在終端輸出日誌，如果需要寫入檔案：

```python
import logging
logging.basicConfig(filename='app.log', level=logging.INFO)
```

---

有問題？請參考 README.md 或建立 Issue！
