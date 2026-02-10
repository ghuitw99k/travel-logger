"""
資料庫模型定義 (Database Models)

包含所有資料表的 SQLAlchemy ORM 模型
"""

# 標準庫
from datetime import datetime

# 專案內部
from app import db


class Trip(db.Model):
    """旅程資料表 (Trips Table)"""
    __tablename__ = 'trips'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    destination = db.Column(db.String(200))
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 關聯
    places = db.relationship('Place', backref='trip', cascade='all, delete-orphan', lazy='dynamic')
    photos = db.relationship('Photo', backref='trip', cascade='all, delete-orphan', lazy='dynamic')
    diaries = db.relationship('Diary', backref='trip', cascade='all, delete-orphan', lazy='dynamic')
    expenses = db.relationship('Expense', backref='trip', cascade='all, delete-orphan', lazy='dynamic')
    
    @property
    def total_expenses(self):
        """計算總花費"""
        return sum(e.amount for e in self.expenses.all())
    
    @property
    def duration_days(self):
        """計算旅程天數"""
        return (self.end_date - self.start_date).days + 1


class Place(db.Model):
    """景點資料表 (Places Table)"""
    __tablename__ = 'places'
    
    id = db.Column(db.Integer, primary_key=True)
    trip_id = db.Column(db.Integer, db.ForeignKey('trips.id'), nullable=False)
    name = db.Column(db.String(200), nullable=False)
    address = db.Column(db.Text)
    latitude = db.Column(db.Numeric(10, 8))
    longitude = db.Column(db.Numeric(11, 8))
    category = db.Column(db.String(50))
    rating = db.Column(db.Integer)
    notes = db.Column(db.Text)
    visit_date = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    photos = db.relationship('Photo', backref='place', lazy='dynamic')
    expenses = db.relationship('Expense', backref='place', lazy='dynamic')


class Photo(db.Model):
    """照片資料表 (Photos Table)"""
    __tablename__ = 'photos'
    
    id = db.Column(db.Integer, primary_key=True)
    trip_id = db.Column(db.Integer, db.ForeignKey('trips.id'), nullable=False)
    place_id = db.Column(db.Integer, db.ForeignKey('places.id'))
    filename = db.Column(db.String(255), nullable=False)
    filepath = db.Column(db.String(500), nullable=False)
    caption = db.Column(db.Text)
    taken_at = db.Column(db.DateTime)
    latitude = db.Column(db.Numeric(10, 8))
    longitude = db.Column(db.Numeric(11, 8))
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)


class Diary(db.Model):
    """日記資料表 (Diaries Table)"""
    __tablename__ = 'diaries'
    
    id = db.Column(db.Integer, primary_key=True)
    trip_id = db.Column(db.Integer, db.ForeignKey('trips.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    title = db.Column(db.String(200))
    content = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Expense(db.Model):
    """花費資料表 (Expenses Table)"""
    __tablename__ = 'expenses'
    
    id = db.Column(db.Integer, primary_key=True)
    trip_id = db.Column(db.Integer, db.ForeignKey('trips.id'), nullable=False)
    place_id = db.Column(db.Integer, db.ForeignKey('places.id'))
    category = db.Column(db.String(50), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    currency = db.Column(db.String(10), default='TWD')
    description = db.Column(db.Text)
    expense_date = db.Column(db.DateTime, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
