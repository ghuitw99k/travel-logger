from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app import db
from app.models import Place, Trip
from datetime import datetime

bp = Blueprint('places', __name__, url_prefix='/places')

@bp.route('/trip/<int:trip_id>/new', methods=['GET', 'POST'])
def new(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    if request.method == 'POST':
        place = Place(
            trip_id=trip_id,
            name=request.form['name'],
            address=request.form.get('address'),
            latitude=float(request.form['latitude']) if request.form.get('latitude') else None,
            longitude=float(request.form['longitude']) if request.form.get('longitude') else None,
            category=request.form.get('category'),
            rating=int(request.form['rating']) if request.form.get('rating') else None,
            notes=request.form.get('notes'),
            visit_date=datetime.strptime(request.form['visit_date'], '%Y-%m-%dT%H:%M') if request.form.get('visit_date') else None
        )
        db.session.add(place)
        db.session.commit()
        flash('景點已新增！', 'success')
        return redirect(url_for('trips.detail', id=trip_id))
    return render_template('places/form.html', place=None, trip=trip)

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    place = Place.query.get_or_404(id)
    if request.method == 'POST':
        place.name = request.form['name']
        place.address = request.form.get('address')
        place.latitude = float(request.form['latitude']) if request.form.get('latitude') else None
        place.longitude = float(request.form['longitude']) if request.form.get('longitude') else None
        place.category = request.form.get('category')
        place.rating = int(request.form['rating']) if request.form.get('rating') else None
        place.notes = request.form.get('notes')
        place.visit_date = datetime.strptime(request.form['visit_date'], '%Y-%m-%dT%H:%M') if request.form.get('visit_date') else None
        db.session.commit()
        flash('景點已更新！', 'success')
        return redirect(url_for('trips.detail', id=place.trip_id))
    return render_template('places/form.html', place=place, trip=place.trip)

@bp.route('/<int:id>/delete', methods=['POST'])
def delete(id):
    place = Place.query.get_or_404(id)
    trip_id = place.trip_id
    db.session.delete(place)
    db.session.commit()
    flash('景點已刪除！', 'info')
    return redirect(url_for('trips.detail', id=trip_id))

@bp.route('/trip/<int:trip_id>/map-data')
def map_data(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    places = trip.places.filter(Place.latitude.isnot(None), Place.longitude.isnot(None)).order_by('visit_date').all()
    
    data = [{
        'id': p.id,
        'name': p.name,
        'lat': float(p.latitude),
        'lng': float(p.longitude),
        'category': p.category,
        'rating': p.rating,
        'visit_date': p.visit_date.isoformat() if p.visit_date else None
    } for p in places]
    
    return jsonify(data)
