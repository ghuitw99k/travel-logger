from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from werkzeug.utils import secure_filename
from app import db
from app.models import Photo, Trip, Place
from datetime import datetime
import os
import exifread

bp = Blueprint('photos', __name__, url_prefix='/photos')

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_exif_data(filepath):
    """讀取照片 EXIF 資訊"""
    try:
        with open(filepath, 'rb') as f:
            tags = exifread.process_file(f)
            
            # 讀取拍攝時間
            taken_at = None
            if 'EXIF DateTimeOriginal' in tags:
                date_str = str(tags['EXIF DateTimeOriginal'])
                taken_at = datetime.strptime(date_str, '%Y:%m:%d %H:%M:%S')
            
            # 讀取 GPS 資訊
            latitude = None
            longitude = None
            if 'GPS GPSLatitude' in tags and 'GPS GPSLongitude' in tags:
                # 簡化版，實際需要更複雜的轉換
                pass
            
            return taken_at, latitude, longitude
    except:
        return None, None, None

@bp.route('/trip/<int:trip_id>/upload', methods=['GET', 'POST'])
def upload(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    if request.method == 'POST':
        if 'photos' not in request.files:
            flash('沒有選擇檔案！', 'warning')
            return redirect(request.url)
        
        files = request.files.getlist('photos')
        place_id = request.form.get('place_id') if request.form.get('place_id') else None
        
        for file in files:
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                # 加上時間戳避免檔名衝突
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f"{timestamp}_{filename}"
                filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                
                # 讀取 EXIF
                taken_at, lat, lng = get_exif_data(filepath)
                
                photo = Photo(
                    trip_id=trip_id,
                    place_id=place_id,
                    filename=filename,
                    filepath=f"/static/uploads/{filename}",
                    caption=request.form.get('caption'),
                    taken_at=taken_at,
                    latitude=lat,
                    longitude=lng
                )
                db.session.add(photo)
        
        db.session.commit()
        flash('照片已上傳！', 'success')
        return redirect(url_for('photos.gallery', trip_id=trip_id))
    
    places = trip.places.all()
    return render_template('photos/upload.html', trip=trip, places=places)

@bp.route('/trip/<int:trip_id>/gallery')
def gallery(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    photos = trip.photos.order_by(Photo.taken_at.desc()).all()
    return render_template('photos/gallery.html', trip=trip, photos=photos)

@bp.route('/<int:id>/delete', methods=['POST'])
def delete(id):
    photo = Photo.query.get_or_404(id)
    trip_id = photo.trip_id
    
    # 刪除實體檔案
    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], photo.filename)
    if os.path.exists(filepath):
        os.remove(filepath)
    
    db.session.delete(photo)
    db.session.commit()
    flash('照片已刪除！', 'info')
    return redirect(url_for('photos.gallery', trip_id=trip_id))
