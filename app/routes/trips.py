from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Trip
from datetime import datetime

bp = Blueprint('trips', __name__, url_prefix='/trips')

@bp.route('/')
def list():
    trips = Trip.query.order_by(Trip.start_date.desc()).all()
    return render_template('trips/list.html', trips=trips)

@bp.route('/<int:id>')
def detail(id):
    trip = Trip.query.get_or_404(id)
    places = trip.places.order_by('visit_date').all()
    return render_template('trips/detail.html', trip=trip, places=places)

@bp.route('/new', methods=['GET', 'POST'])
def new():
    if request.method == 'POST':
        trip = Trip(
            name=request.form['name'],
            start_date=datetime.strptime(request.form['start_date'], '%Y-%m-%d').date(),
            end_date=datetime.strptime(request.form['end_date'], '%Y-%m-%d').date(),
            destination=request.form.get('destination'),
            description=request.form.get('description')
        )
        db.session.add(trip)
        db.session.commit()
        flash('旅程已建立！', 'success')
        return redirect(url_for('trips.detail', id=trip.id))
    return render_template('trips/form.html', trip=None)

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    trip = Trip.query.get_or_404(id)
    if request.method == 'POST':
        trip.name = request.form['name']
        trip.start_date = datetime.strptime(request.form['start_date'], '%Y-%m-%d').date()
        trip.end_date = datetime.strptime(request.form['end_date'], '%Y-%m-%d').date()
        trip.destination = request.form.get('destination')
        trip.description = request.form.get('description')
        db.session.commit()
        flash('旅程已更新！', 'success')
        return redirect(url_for('trips.detail', id=trip.id))
    return render_template('trips/form.html', trip=trip)

@bp.route('/<int:id>/delete', methods=['POST'])
def delete(id):
    trip = Trip.query.get_or_404(id)
    db.session.delete(trip)
    db.session.commit()
    flash('旅程已刪除！', 'info')
    return redirect(url_for('trips.list'))
