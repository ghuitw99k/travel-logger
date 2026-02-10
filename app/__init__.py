"""
Flask 應用程式初始化模組 (Flask Application Initialization)
"""

# 第三方套件
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

# 專案內部
from utils.logger import logger

db = SQLAlchemy()
migrate = Migrate()


def create_app():
    """建立並設定 Flask 應用程式"""
    app = Flask(__name__)
    app.config.from_object('config.Config')
    
    db.init_app(app)
    migrate.init_app(app, db)
    
    logger.info("Flask 應用程式初始化中...")
    
    # 註冊藍圖
    from app.routes import trips, places, photos, diaries, expenses
    app.register_blueprint(trips.bp)
    app.register_blueprint(places.bp)
    app.register_blueprint(photos.bp)
    app.register_blueprint(diaries.bp)
    app.register_blueprint(expenses.bp)
    
    logger.info("所有藍圖註冊完成")
    
    # 首頁路由
    @app.route('/')
    def index():
        from app.models import Trip
        trips = Trip.query.order_by(Trip.start_date.desc()).limit(5).all()
        logger.debug("首頁載入，顯示 {count} 個最近旅程", count=len(trips))
        return render_template('index.html', trips=trips)
    
    return app
