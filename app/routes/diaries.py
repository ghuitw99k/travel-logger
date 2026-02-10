from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Diary, Trip
from datetime import datetime

bp = Blueprint('diaries', __name__, url_prefix='/diaries')

@bp.route('/trip/<int:trip_id>')
def list(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    diaries = trip.diaries.order_by(Diary.date.desc()).all()
    return render_template('diaries/list.html', trip=trip, diaries=diaries)

@bp.route('/trip/<int:trip_id>/new', methods=['GET', 'POST'])
def new(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    if request.method == 'POST':
        diary = Diary(
            trip_id=trip_id,
            date=datetime.strptime(request.form['date'], '%Y-%m-%d').date(),
            title=request.form.get('title'),
            content=request.form.get('content')
        )
        db.session.add(diary)
        db.session.commit()
        flash('日記已新增！', 'success')
        return redirect(url_for('diaries.list', trip_id=trip_id))
    return render_template('diaries/form.html', diary=None, trip=trip)

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    diary = Diary.query.get_or_404(id)
    if request.method == 'POST':
        diary.date = datetime.strptime(request.form['date'], '%Y-%m-%d').date()
        diary.title = request.form.get('title')
        diary.content = request.form.get('content')
        db.session.commit()
        flash('日記已更新！', 'success')
        return redirect(url_for('diaries.list', trip_id=diary.trip_id))
    return render_template('diaries/form.html', diary=diary, trip=diary.trip)

@bp.route('/<int:id>/delete', methods=['POST'])
def delete(id):
    diary = Diary.query.get_or_404(id)
    trip_id = diary.trip_id
    db.session.delete(diary)
    db.session.commit()
    flash('日記已刪除！', 'info')
    return redirect(url_for('diaries.list', trip_id=trip_id))
