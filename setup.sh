#!/bin/bash
# 快速設定腳本

echo "🚀 開始設定旅遊記錄系統..."

# 1. 建立虛擬環境（如果需要）
if [ ! -d "venv" ]; then
    echo "📦 建立虛擬環境..."
    python3 -m venv venv
fi

# 2. 啟用虛擬環境並安裝套件
echo "📚 安裝 Python 套件..."
source venv/bin/activate 2>/dev/null || . venv/Scripts/activate 2>/dev/null
pip install -r requirements.txt

# 3. 設定環境變數
if [ ! -f ".env" ]; then
    echo "⚙️  建立 .env 檔案..."
    cp .env.example .env
    echo "請編輯 .env 檔案設定資料庫連線！"
fi

# 4. 建立 uploads 資料夾
echo "📁 建立上傳資料夾..."
mkdir -p app/static/uploads

# 5. 初始化資料庫（如果需要）
if [ ! -d "migrations" ]; then
    echo "🗄️  初始化資料庫..."
    flask db init
    flask db migrate -m "Initial migration"
    flask db upgrade
else
    echo "⚠️  資料庫已存在，跳過初始化"
    echo "如果需要重新初始化，請先刪除 migrations 資料夾"
fi

echo ""
echo "✅ 設定完成！"
echo ""
echo "下一步："
echo "1. 編輯 .env 檔案設定資料庫連線"
echo "2. 執行 'python run.py' 啟動應用"
echo "3. 開啟瀏覽器訪問 http://localhost:5000"
echo ""
