# ✈️ 旅遊記錄系統 (Travel Logger)

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![Flask](https://img.shields.io/badge/Flask-3.0+-lightgrey)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-14+-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

## 📝 專案描述

一個功能完整的旅遊記錄網頁應用，可記錄旅程、景點、照片、日記與花費，並在 OpenStreetMap 地圖上視覺化展示旅遊路線。

### 🎯 主要功能

- **景點管理** (Places Management) - 記錄景點資訊、評分、分類，並在地圖上標記
- **照片相簿** (Photo Gallery) - 上傳照片並自動讀取 EXIF 資訊（拍攝時間、GPS 座標）
- **旅遊日記** (Travel Diary) - 支援 Markdown 格式的每日旅遊記錄
- **花費追蹤** (Expense Tracking) - 記錄花費並產生視覺化統計圖表
- **路線地圖** (Route Map) - 使用 OpenStreetMap 顯示景點路線與時間軸
- **資料視覺化** (Data Visualization) - 使用 Chart.js 產生花費圖表

### 🏷️ 技術標籤

`Python` `Flask` `PostgreSQL` `SQLAlchemy` `Bootstrap 5` `Leaflet.js` `OpenStreetMap` `Chart.js`

---

## 📜 版本更新記錄

所有版本更新的詳細資訊，請參閱 [CHANGELOG.md](CHANGELOG.md)

**目前版本**: v1.0.0

---

## ⚡ 快速開始

### 前置需求 (Prerequisites)

- **Python 3.8+**
- **PostgreSQL 14+** 或 SQLite 3.x（開發測試用）
- **Git**

### 一鍵安裝

```bash
# 1. 複製專案
git clone https://github.com/your-username/travel-logger.git
cd travel-logger

# 2. 安裝 Python 套件
pip install -r requirements.txt

# 3. 設定環境變數
cp .env.example .env
# 編輯 .env 設定資料庫連線

# 4. 初始化資料庫
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# 5. 啟動應用
python run.py
```

開啟瀏覽器訪問：**http://localhost:5000**

---

## 🏗️ 系統架構

```mermaid
graph TB
    subgraph "前端層 (Frontend)"
        A[🖥️ Web UI<br/>Bootstrap 5 介面]
        B[🗺️ Leaflet.js<br/>地圖視覺化]
        C[📊 Chart.js<br/>圖表展示]
    end
    
    subgraph "應用層 (Application)"
        D[🌐 Flask App<br/>Web 應用框架]
        E[🔧 RESTful Routes<br/>路由控制器]
        F[📦 SQLAlchemy ORM<br/>資料庫抽象層]
    end
    
    subgraph "資料層 (Data)"
        G[(🗄️ PostgreSQL<br/>主要資料庫)]
        H[📁 File Storage<br/>照片儲存]
    end
    
    subgraph "外部服務 (External)"
        I[🗺️ OpenStreetMap<br/>地圖圖磚服務]
        J[📡 EXIF Reader<br/>照片資訊讀取]
    end
    
    A --> D
    B --> I
    C --> D
    D --> E
    E --> F
    F --> G
    E --> H
    J --> E
    
    classDef frontend fill:#e3f2fd,stroke:#1976d2,stroke-width:2px
    classDef application fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    classDef data fill:#e8f5e8,stroke:#388e3c,stroke-width:2px
    classDef external fill:#fff3e0,stroke:#f57c00,stroke-width:2px
    
    class A,B,C frontend
    class D,E,F application
    class G,H data
    class I,J external
```

---

## 📂 專案結構

```
travel-logger/
├── app/
│   ├── __init__.py           # Flask 應用初始化
│   ├── models.py             # SQLAlchemy 資料模型
│   ├── routes/               # 路由模組
│   │   ├── trips.py          # 旅程管理
│   │   ├── places.py         # 景點管理
│   │   ├── photos.py         # 照片管理
│   │   ├── diaries.py        # 日記管理
│   │   └── expenses.py       # 花費管理
│   ├── templates/            # Jinja2 HTML 模板
│   │   ├── base.html         # 基礎模板
│   │   ├── index.html        # 首頁
│   │   ├── trips/            # 旅程相關頁面
│   │   ├── places/           # 景點相關頁面
│   │   ├── photos/           # 照片相關頁面
│   │   ├── diaries/          # 日記相關頁面
│   │   └── expenses/         # 花費相關頁面
│   └── static/               # 靜態資源
│       ├── css/              # 樣式表
│       ├── js/               # JavaScript
│       └── uploads/          # 上傳的照片
├── migrations/               # 資料庫遷移檔案
├── config.py                 # 應用設定
├── run.py                    # 啟動腳本
├── requirements.txt          # Python 套件清單
├── .env.example              # 環境變數範例
├── .gitignore                # Git 忽略清單
├── README.md                 # 本檔案
├── CHANGELOG.md              # 版本更新記錄
├── INSTALL.md                # 詳細安裝指南
└── FEATURES.md               # 功能清單
```

---

## 📦 安裝指南

### 方式 1：PostgreSQL（推薦用於生產環境）

```bash
# 安裝 PostgreSQL
sudo apt-get install postgresql postgresql-contrib  # Ubuntu/Debian
brew install postgresql                             # macOS

# 建立資料庫
sudo -u postgres psql
CREATE DATABASE travel_logger;
\q

# 設定環境變數
echo "DATABASE_URL=postgresql://postgres:password@localhost/travel_logger" > .env

# 初始化資料庫
flask db upgrade
```

### 方式 2：SQLite（快速測試）

```bash
# 修改 config.py
# SQLALCHEMY_DATABASE_URI = 'sqlite:///travel_logger.db'

# 建立資料庫
python -c "from app import create_app, db; app=create_app(); app.app_context().push(); db.create_all()"
```

### Docker 部署（規劃中）

```bash
# 建置映像
docker build -t travel-logger .

# 執行容器
docker run -d -p 5000:5000 \
  -e DATABASE_URL=postgresql://... \
  travel-logger
```

---

## 🚀 使用方法

### 1️⃣ 建立旅程

1. 點擊「新增旅程」
2. 填寫旅程名稱、日期、目的地
3. 儲存後進入旅程詳情頁

### 2️⃣ 新增景點

1. 在旅程頁面點擊「新增景點」
2. 填寫景點資訊（名稱、地址、座標、分類、評分）
3. 景點會自動顯示在地圖上

**取得座標的方式**：
- 使用 Google Maps：右鍵點擊位置 → 複製經緯度
- 使用瀏覽器定位：允許位置存取後自動填入

### 3️⃣ 上傳照片

1. 點擊「上傳照片」
2. 選擇多張照片（支援 JPG、PNG）
3. 可選擇關聯到特定景點
4. 系統自動讀取 EXIF 資訊（拍攝時間、GPS）

### 4️⃣ 寫旅遊日記

1. 點擊「寫日記」
2. 選擇日期，填寫標題與內容
3. 支援 Markdown 語法

### 5️⃣ 記錄花費

1. 點擊「記帳」
2. 選擇類別（交通、餐飲、住宿等）
3. 填寫金額、幣別、時間
4. 系統自動統計並產生圖表

---

## 🌐 API 端點 (API Endpoints)

### 旅程管理 (Trips)

```
GET    /trips              # 取得旅程列表
GET    /trips/<id>         # 取得旅程詳情
POST   /trips/new          # 建立新旅程
POST   /trips/<id>/edit    # 編輯旅程
POST   /trips/<id>/delete  # 刪除旅程
```

### 景點管理 (Places)

```
POST   /places/trip/<trip_id>/new       # 新增景點
POST   /places/<id>/edit                # 編輯景點
POST   /places/<id>/delete              # 刪除景點
GET    /places/trip/<trip_id>/map-data  # 取得地圖資料 (JSON)
```

### 照片管理 (Photos)

```
POST   /photos/trip/<trip_id>/upload    # 上傳照片
GET    /photos/trip/<trip_id>/gallery   # 查看相簿
POST   /photos/<id>/delete              # 刪除照片
```

### 日記管理 (Diaries)

```
GET    /diaries/trip/<trip_id>       # 取得日記列表
POST   /diaries/trip/<trip_id>/new   # 新增日記
POST   /diaries/<id>/edit            # 編輯日記
POST   /diaries/<id>/delete          # 刪除日記
```

### 花費管理 (Expenses)

```
GET    /expenses/trip/<trip_id>           # 取得花費列表
POST   /expenses/trip/<trip_id>/new       # 新增花費
POST   /expenses/<id>/edit                # 編輯花費
POST   /expenses/<id>/delete              # 刪除花費
GET    /expenses/trip/<trip_id>/chart-data # 取得圖表資料 (JSON)
```

---

## 🗄️ 資料庫結構

```mermaid
erDiagram
    TRIP ||--o{ PLACE : has
    TRIP ||--o{ PHOTO : contains
    TRIP ||--o{ DIARY : includes
    TRIP ||--o{ EXPENSE : records
    PLACE ||--o{ PHOTO : captures
    PLACE ||--o{ EXPENSE : spends
    
    TRIP {
        int id PK
        string name
        date start_date
        date end_date
        string destination
        text description
        timestamp created_at
    }
    
    PLACE {
        int id PK
        int trip_id FK
        string name
        text address
        decimal latitude
        decimal longitude
        string category
        int rating
        text notes
        timestamp visit_date
    }
    
    PHOTO {
        int id PK
        int trip_id FK
        int place_id FK
        string filename
        string filepath
        text caption
        timestamp taken_at
        decimal latitude
        decimal longitude
    }
    
    DIARY {
        int id PK
        int trip_id FK
        date date
        string title
        text content
        timestamp created_at
    }
    
    EXPENSE {
        int id PK
        int trip_id FK
        int place_id FK
        string category
        decimal amount
        string currency
        text description
        timestamp expense_date
    }
```

---

## 🧪 測試說明

```bash
# 執行單元測試（待實作）
pytest tests/

# 程式碼品質檢查
flake8 app/
black app/ --check

# 安全性掃描
bandit -r app/
```

---

## 🛠️ 開發指南

### 新增功能模組

1. 在 `app/routes/` 建立新的路由檔案
2. 在 `app/models.py` 新增資料模型
3. 建立對應的 HTML 模板
4. 註冊 Blueprint 到 `app/__init__.py`

### 資料庫遷移

```bash
# 產生遷移腳本
flask db migrate -m "描述變更內容"

# 套用遷移
flask db upgrade

# 回退遷移
flask db downgrade
```

---

## 🤝 貢獻指南

歡迎提交 Pull Request！請遵循以下步驟：

1. Fork 這個專案
2. 建立功能分支 (`git checkout -b feature/AmazingFeature`)
3. Commit 你的變更 (`git commit -m 'Add some AmazingFeature'`)
4. Push 到分支 (`git push origin feature/AmazingFeature`)
5. 開啟 Pull Request

### Commit 訊息規範

```
feat: 新增功能
fix: 修復錯誤
docs: 文件更新
style: 程式碼格式調整
refactor: 程式碼重構
test: 測試相關
chore: 建置工具或輔助工具變動
```

---

## 📄 授權資訊

本專案採用 MIT 授權條款 - 詳見 [LICENSE](LICENSE) 檔案

---

## 🙏 致謝

- [Flask](https://flask.palletsprojects.com/) - Python Web 框架
- [Bootstrap 5](https://getbootstrap.com/) - 前端 UI 框架
- [Leaflet.js](https://leafletjs.com/) - 互動式地圖庫
- [OpenStreetMap](https://www.openstreetmap.org/) - 開放街圖資料
- [Chart.js](https://www.chartjs.org/) - JavaScript 圖表庫

---

## 📞 聯絡方式

專案連結: [https://github.com/your-username/travel-logger](https://github.com/your-username/travel-logger)

---

**建立於 2026 | Made with ❤️ by OpenClaw AI**
