from flask import Blueprint, render_template, request, jsonify, redirect, url_for, flash, session
from flask_login import login_required, current_user, login_user, logout_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from .models import User, Checklist
from . import db

admin = Blueprint('admin', __name__)

@admin.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    """Admin login page"""
    error = None
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Check if user exists and is admin
        user = User.query.filter_by(email=email).first()
        if user and user.is_admin and check_password_hash(user.password, password):
            login_user(user)
            session['is_admin'] = True
            flash('Admin login successful!', 'success')
            return redirect(url_for('admin.admin_dashboard'))
        else:
            error = 'Invalid admin credentials!'
    
    return render_template('admin/login.html', error=error)

@admin.route('/admin/logout')
def admin_logout():
    """Admin logout"""
    # Clear admin session
    session.pop('is_admin', None)
    
    # Logout the user if they're logged in
    if current_user.is_authenticated:
        logout_user()
    
    # Clear any other session data
    session.clear()
    
    return redirect(url_for('main.home', logout_success='true'))

def admin_required(f):
    """Decorator to check if user is admin"""
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin or not session.get('is_admin'):
            flash('Access denied. Admin privileges required.', 'error')
            return redirect(url_for('admin.admin_login'))
        return f(*args, **kwargs)
    return decorated_function

@admin.route('/admin')
@login_required
@admin_required
def admin_dashboard():
    """Admin dashboard overview"""
    # Get statistics
    total_users = User.query.count()
    total_checklists = Checklist.query.count()
    active_users = User.query.filter_by(is_active=True).count()
    
    # Get recent activities (last 10 user registrations and checklist creations)
    recent_users = User.query.order_by(User.created_at.desc()).limit(5).all()
    recent_checklists = Checklist.query.order_by(Checklist.created_at.desc()).limit(5).all()
    
    # Create recent activities list
    recent_activities = []
    
    # Add recent user registrations
    for user in recent_users:
        recent_activities.append({
            'icon': 'user-plus',
            'text': f'New user registered: {user.username or user.email}',
            'time': user.created_at.strftime('%b %d, %Y at %I:%M %p') if user.created_at else 'Unknown'
        })
    
    # Add recent checklist creations
    for checklist in recent_checklists:
        recent_activities.append({
            'icon': 'list-checks',
            'text': f'Checklist created: {checklist.title or "Untitled"} by {checklist.user.username or checklist.user.email}',
            'time': checklist.created_at.strftime('%b %d, %Y at %I:%M %p') if checklist.created_at else 'Unknown'
        })
    
    # Sort by time (most recent first) and take top 10
    recent_activities.sort(key=lambda x: x['time'], reverse=True)
    recent_activities = recent_activities[:10]
    
    return render_template('admin/dashboard.html',
                         total_users=total_users,
                         total_checklists=total_checklists,
                         active_users=active_users,
                         recent_activities=recent_activities)

@admin.route('/admin/users')
@login_required
@admin_required
def admin_users():
    """Manage all users"""
    users = User.query.order_by(User.created_at.desc()).all()
    return render_template('admin/users.html', users=users)

@admin.route('/admin/users/<int:user_id>')
@login_required
@admin_required
def admin_user_detail(user_id):
    """View user details"""
    user = User.query.get_or_404(user_id)
    checklists = Checklist.query.filter_by(user_id=user_id).order_by(Checklist.created_at.desc()).all()
    return render_template('admin/user_detail.html', user=user, checklists=checklists)

@admin.route('/admin/users/<int:user_id>/toggle_status', methods=['POST'])
@login_required
@admin_required
def toggle_user_status(user_id):
    """Toggle user active/inactive status"""
    user = User.query.get_or_404(user_id)
    
    if user.id == current_user.id:
        return jsonify({'success': False, 'error': 'Cannot modify your own account'})
    
    user.is_active = not user.is_active
    db.session.commit()
    
    return jsonify({'success': True, 'is_active': user.is_active})

@admin.route('/admin/users/<int:user_id>/toggle_admin', methods=['POST'])
@login_required
@admin_required
def toggle_admin_status(user_id):
    """Toggle user admin privileges"""
    user = User.query.get_or_404(user_id)
    
    if user.id == current_user.id:
        return jsonify({'success': False, 'error': 'Cannot modify your own admin status'})
    
    user.is_admin = not user.is_admin
    db.session.commit()
    
    return jsonify({'success': True, 'is_admin': user.is_admin})

@admin.route('/admin/users/<int:user_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_user(user_id):
    """Delete a user and all their data"""
    user = User.query.get_or_404(user_id)
    
    if user.id == current_user.id:
        return jsonify({'success': False, 'error': 'Cannot delete your own account'})
    
    # Delete all user's checklists
    Checklist.query.filter_by(user_id=user_id).delete()
    
    # Delete the user
    db.session.delete(user)
    db.session.commit()
    
    return jsonify({'success': True})

@admin.route('/admin/users/create', methods=['GET', 'POST'])
@login_required
@admin_required
def create_user():
    """Create a new user"""
    if request.method == 'POST':
        data = request.get_json()
        
        email = data.get('email', '').strip()
        username = data.get('username', '').strip()
        password = data.get('password', '').strip()
        is_admin = data.get('is_admin', False)
        
        # Validation
        if not email or not password:
            return jsonify({'success': False, 'error': 'Email and password are required'})
        
        if User.query.filter_by(email=email).first():
            return jsonify({'success': False, 'error': 'Email already exists'})
        
        if username and User.query.filter_by(username=username).first():
            return jsonify({'success': False, 'error': 'Username already exists'})
        
        # Create user
        new_user = User(
            email=email,
            username=username if username else None,
            password=generate_password_hash(password),
            is_admin=is_admin,
            created_at=datetime.now()
        )
        
        db.session.add(new_user)
        db.session.commit()
        
        return jsonify({'success': True, 'user_id': new_user.id})
    
    return render_template('admin/create_user.html')

@admin.route('/admin/checklists')
@login_required
@admin_required
def admin_checklists():
    """View all checklists"""
    checklists = Checklist.query.order_by(Checklist.created_at.desc()).all()
    return render_template('admin/checklists.html', checklists=checklists)

@admin.route('/admin/checklists/<int:checklist_id>')
@login_required
@admin_required
def admin_checklist_detail(checklist_id):
    """View checklist details"""
    checklist = Checklist.query.get_or_404(checklist_id)
    return render_template('admin/checklist_detail.html', checklist=checklist)

@admin.route('/admin/checklists/<int:checklist_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_checklist(checklist_id):
    """Delete a checklist"""
    checklist = Checklist.query.get_or_404(checklist_id)
    db.session.delete(checklist)
    db.session.commit()
    
    return jsonify({'success': True})

@admin.route('/admin/analytics')
@login_required
@admin_required
def admin_analytics():
    """Analytics and reports"""
    # Get basic statistics
    total_users = User.query.count()
    active_users = User.query.filter_by(is_active=True).count()
    total_checklists = Checklist.query.count()
    admin_users = User.query.filter_by(is_admin=True).count()
    
    # Get recent activities (last 10 user registrations and checklist creations)
    recent_users = User.query.order_by(User.created_at.desc()).limit(5).all()
    recent_checklists = Checklist.query.order_by(Checklist.created_at.desc()).limit(5).all()
    
    # Create recent activities list
    recent_activities = []
    
    # Add recent user registrations
    for user in recent_users:
        recent_activities.append({
            'icon': 'user-plus',
            'text': f'New user registered: {user.username or user.email}',
            'time': user.created_at.strftime('%b %d, %Y at %I:%M %p') if user.created_at else 'Unknown'
        })
    
    # Add recent checklist creations
    for checklist in recent_checklists:
        recent_activities.append({
            'icon': 'list-checks',
            'text': f'Checklist created: {checklist.title or "Untitled"} by {checklist.user.username or checklist.user.email}',
            'time': checklist.created_at.strftime('%b %d, %Y at %I:%M %p') if checklist.created_at else 'Unknown'
        })
    
    # Sort by time (most recent first) and take top 10
    recent_activities.sort(key=lambda x: x['time'], reverse=True)
    recent_activities = recent_activities[:10]
    
    return render_template('admin/analytics.html',
                         total_users=total_users,
                         active_users=active_users,
                         total_checklists=total_checklists,
                         admin_users=admin_users,
                         recent_activities=recent_activities)

@admin.route('/admin/settings')
@login_required
@admin_required
def admin_settings():
    """Admin settings"""
    return render_template('admin/settings.html')

@admin.route('/admin/setup', methods=['GET', 'POST'])
def admin_setup():
    """Temporary route to create admin user"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        username = request.form.get('username', '').strip()
        
        # Check if user exists
        user = User.query.filter_by(email=email).first()
        if user:
            # Make existing user admin
            user.is_admin = True
            if username:
                user.username = username
            db.session.commit()
            flash('User made admin successfully!', 'success')
            return redirect(url_for('admin.admin_login'))
        else:
            # Create new admin user
            new_user = User(
                email=email,
                username=username if username else None,
                password=generate_password_hash(password),
                is_admin=True,
                created_at=datetime.now()
            )
            db.session.add(new_user)
            db.session.commit()
            flash('Admin user created successfully!', 'success')
            return redirect(url_for('admin.admin_login'))
    
    return render_template('admin/setup.html')
