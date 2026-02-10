from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app import db
from app.models import Expense, Trip, Place
from datetime import datetime
from collections import defaultdict

bp = Blueprint('expenses', __name__, url_prefix='/expenses')

@bp.route('/trip/<int:trip_id>')
def list(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    expenses = trip.expenses.order_by(Expense.expense_date.desc()).all()
    
    # 按類別統計
    by_category = defaultdict(float)
    for e in expenses:
        by_category[e.category] += float(e.amount)
    
    return render_template('expenses/list.html', trip=trip, expenses=expenses, by_category=dict(by_category))

@bp.route('/trip/<int:trip_id>/new', methods=['GET', 'POST'])
def new(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    if request.method == 'POST':
        expense = Expense(
            trip_id=trip_id,
            place_id=request.form.get('place_id') if request.form.get('place_id') else None,
            category=request.form['category'],
            amount=float(request.form['amount']),
            currency=request.form.get('currency', 'TWD'),
            description=request.form.get('description'),
            expense_date=datetime.strptime(request.form['expense_date'], '%Y-%m-%dT%H:%M')
        )
        db.session.add(expense)
        db.session.commit()
        flash('花費已新增！', 'success')
        return redirect(url_for('expenses.list', trip_id=trip_id))
    
    places = trip.places.all()
    return render_template('expenses/form.html', expense=None, trip=trip, places=places)

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    expense = Expense.query.get_or_404(id)
    if request.method == 'POST':
        expense.place_id = request.form.get('place_id') if request.form.get('place_id') else None
        expense.category = request.form['category']
        expense.amount = float(request.form['amount'])
        expense.currency = request.form.get('currency', 'TWD')
        expense.description = request.form.get('description')
        expense.expense_date = datetime.strptime(request.form['expense_date'], '%Y-%m-%dT%H:%M')
        db.session.commit()
        flash('花費已更新！', 'success')
        return redirect(url_for('expenses.list', trip_id=expense.trip_id))
    
    places = expense.trip.places.all()
    return render_template('expenses/form.html', expense=expense, trip=expense.trip, places=places)

@bp.route('/<int:id>/delete', methods=['POST'])
def delete(id):
    expense = Expense.query.get_or_404(id)
    trip_id = expense.trip_id
    db.session.delete(expense)
    db.session.commit()
    flash('花費已刪除！', 'info')
    return redirect(url_for('expenses.list', trip_id=trip_id))

@bp.route('/trip/<int:trip_id>/chart-data')
def chart_data(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    expenses = trip.expenses.all()
    
    by_category = defaultdict(float)
    for e in expenses:
        by_category[e.category] += float(e.amount)
    
    return jsonify({
        'labels': list(by_category.keys()),
        'data': list(by_category.values())
    })
