from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from .models import User
from . import db
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import InputRequired, Email, Length
import json
from datetime import datetime

main = Blueprint('main', __name__)

# ----- Forms -----

class RegisterForm(FlaskForm):
    email = StringField('Email', validators=[InputRequired(), Email(), Length(max=100)])
    password = PasswordField('Password', validators=[InputRequired(), Length(min=6)])
    submit = SubmitField('Register')

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[InputRequired(), Email()])
    password = PasswordField('Password', validators=[InputRequired()])
    submit = SubmitField('Login')

# ----- Routes -----

@main.route('/')
def home():
    return render_template('home.html')

@main.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        existing_user = User.query.filter_by(email=form.email.data).first()
        if existing_user:
            flash('Email already registered.')
            return redirect(url_for('main.register'))

        hashed_pw = generate_password_hash(form.password.data)
        new_user = User(email=form.email.data, password=hashed_pw)
        db.session.add(new_user)
        db.session.commit()
        flash('Registered successfully. Please login.')
        return redirect(url_for('main.login'))
    return render_template('register.html', form=form)

@main.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            return redirect(url_for('main.dashboard'))
        flash('Invalid credentials')
    return render_template('login.html', form=form)

@main.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.home'))

@main.route('/profile')
@login_required
def profile():
    return render_template('profile.html')

@main.route('/update_username', methods=['POST'])
@login_required
def update_username():
    try:
        data = request.get_json()
        new_username = data.get('username', '').strip()
        
        if not new_username:
            return jsonify({'success': False, 'error': 'Username cannot be empty'})
        
        if len(new_username) > 50:
            return jsonify({'success': False, 'error': 'Username is too long (max 50 characters)'})
        
        # Check if username is already taken
        existing_user = User.query.filter_by(username=new_username).first()
        if existing_user and existing_user.id != current_user.id:
            return jsonify({'success': False, 'error': 'Username is already taken'})
        
        # Update the username
        current_user.username = new_username
        db.session.commit()
        
        return jsonify({'success': True})
        
    except Exception as e:
        db.session.rollback()
        print(f"Error updating username: {str(e)}")  # Debug logging
        return jsonify({'success': False, 'error': f'An error occurred while updating username: {str(e)}'})

from .utils import generate_checklist
from .models import Checklist
from . import db

@main.route('/dashboard', methods=['GET', 'POST'])
@login_required
def dashboard():
    if request.method == 'POST':
        title = request.form.get('title')
        prompt = request.form.get('prompt')

        if not prompt:
            flash("Please enter a prompt.")
            return redirect(url_for('main.dashboard'))

        # Generate checklist using AI
        checklist_items = generate_checklist(prompt)

        # Check if it's an AJAX request
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return render_template('checklist.html', title=title or prompt, checklist=checklist_items, is_saved=False)
        
        return render_template('checklist.html', title=title or prompt, checklist=checklist_items, is_saved=False)

    return render_template('dashboard.html')



from flask import send_file, request, make_response
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from flask import Blueprint



@main.route('/generate_pdf', methods=['POST'])
def generate_pdf():
    title = request.form.get('title', 'Checklist')
    checklist = request.form.getlist('checklist')  # All items
    checkbox_states_json = request.form.get('checkbox_states', '{}')
    
    print(f"PDF Generation Debug:")
    print(f"Title: {title}")
    print(f"Checklist items: {len(checklist)}")
    print(f"Checkbox states JSON: {checkbox_states_json}")
    
    # Parse checkbox states
    try:
        checkbox_states = json.loads(checkbox_states_json)
        print(f"Parsed checkbox states: {checkbox_states}")
    except json.JSONDecodeError as e:
        print(f"JSON decode error: {e}")
        checkbox_states = {}

    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter

    # Header
    y = height - 50
    p.setFont("Helvetica-Bold", 18)
    p.drawString(50, y, title)
    y -= 40

    # Add date
    p.setFont("Helvetica", 10)
    p.drawString(50, y, f"Generated on: {datetime.now().strftime('%B %d, %Y')}")
    y -= 30

    # Start checklist content
    p.setFont("Helvetica", 12)
    current_section = None
    item_index = 0
    
    for item in checklist:
        if y < 80:  # Check if we need a new page
            p.showPage()
            y = height - 50
            p.setFont("Helvetica", 12)
        
        if item.startswith('##SECTION##'):
            # Section header
            current_section = item.replace('##SECTION##', '').strip()
            p.setFont("Helvetica-Bold", 14)
            p.drawString(50, y, current_section)
            p.setFont("Helvetica", 12)
            y -= 25
        else:
            # Checklist item
            clean_item = item.replace('[ ]', '').strip()
            
            # Check if this item is checked
            checkbox_id = f"item-{item_index + 1}"
            is_checked = checkbox_states.get(checkbox_id, False)
            
            print(f"Item {item_index + 1}: {checkbox_id} - Checked: {is_checked}")
            
            # Draw checkbox
            p.rect(50, y-3, 8, 8, stroke=1, fill=0)
            
            # Draw checkmark if checked
            if is_checked:
                p.setFont("Helvetica-Bold", 10)
                p.drawString(52, y-1, "✓")
                p.setFont("Helvetica", 12)
            
            # Draw item text with proper wrapping
            text = clean_item
            max_width = width - 120  # Leave space for checkbox and margins
            
            # Simple text wrapping
            words = text.split()
            lines = []
            current_line = ""
            
            for word in words:
                test_line = current_line + " " + word if current_line else word
                if p.stringWidth(test_line, "Helvetica", 12) <= max_width:
                    current_line = test_line
                else:
                    if current_line:
                        lines.append(current_line)
                    current_line = word
            
            if current_line:
                lines.append(current_line)
            
            # Draw the lines
            for line in lines:
                p.drawString(70, y, line)
                y -= 18
                if y < 80:  # Check if we need a new page
                    p.showPage()
                    y = height - 50
                    p.setFont("Helvetica", 12)
            
            y -= 8  # Extra space between items
            item_index += 1

    p.save()
    buffer.seek(0)

    response = make_response(send_file(
        buffer,
        mimetype='application/pdf',
        download_name=f'{title.replace(" ", "_")}_checklist.pdf',
        as_attachment=True
    ))
    return response


@main.route('/save_checklist', methods=['POST'])
@login_required
def save_checklist():
    try:
        print("Save checklist route called")
        data = request.get_json()
        print(f"Received data: {data}")
        
        if not data:
            print("No data received")
            return jsonify({'success': False, 'error': 'No data received'})
        
        title = data.get('title', 'Untitled Checklist')
        checklist_items = data.get('checklist', [])
        checkbox_states = data.get('checkbox_states', {})
        
        print(f"Title: {title}")
        print(f"Checklist items: {checklist_items}")
        print(f"Checkbox states: {checkbox_states}")
        
        # Convert checklist items to string for storage
        checklist_content = '\n'.join(checklist_items)
        
        # Convert checkbox states to JSON string
        checkbox_states_json = json.dumps(checkbox_states)
        
        # Create new checklist entry
        saved_checklist = Checklist(
            title=title,
            content=checklist_content,
            checkbox_states=checkbox_states_json,
            user_id=current_user.id
        )
        
        print(f"Created checklist object: {saved_checklist}")
        
        db.session.add(saved_checklist)
        db.session.commit()
        
        print(f"Checklist saved with ID: {saved_checklist.id}")
        
        return jsonify({
            'success': True,
            'message': 'Checklist saved successfully',
            'checklist_id': saved_checklist.id
        })
        
    except Exception as e:
        print(f"Error saving checklist: {e}")
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)})


@main.route('/history')
@login_required
def history():
    # Get all saved checklists for the current user
    saved_checklists = Checklist.query.filter_by(user_id=current_user.id).order_by(Checklist.created_at.desc()).all()
    return render_template('history.html', checklists=saved_checklists, now=datetime.now())


@main.route('/view_checklist/<int:checklist_id>')
@login_required
def view_checklist(checklist_id):
    checklist = Checklist.query.filter_by(id=checklist_id, user_id=current_user.id).first()
    if not checklist:
        flash('Checklist not found.')
        return redirect(url_for('main.history'))
    
    # Parse checklist content and checkbox states
    checklist_items = checklist.content.split('\n')
    checkbox_states = json.loads(checklist.checkbox_states) if checklist.checkbox_states else {}
    
    return render_template('checklist.html', 
                         title=checklist.title, 
                         checklist=checklist_items,
                         saved_checkbox_states=checkbox_states,
                         is_saved=True)


@main.route('/download_checklist_pdf/<int:checklist_id>')
@login_required
def download_checklist_pdf(checklist_id):
    checklist = Checklist.query.filter_by(id=checklist_id, user_id=current_user.id).first()
    if not checklist:
        flash('Checklist not found.')
        return redirect(url_for('main.history'))
    
    # Parse checklist content and checkbox states
    checklist_items = checklist.content.split('\n')
    checkbox_states = json.loads(checklist.checkbox_states) if checklist.checkbox_states else {}
    
    # Generate PDF using existing logic
    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter

    # Header
    y = height - 50
    p.setFont("Helvetica-Bold", 18)
    p.drawString(50, y, checklist.title)
    y -= 40

    # Add date
    p.setFont("Helvetica", 10)
    p.drawString(50, y, f"Generated on: {datetime.now().strftime('%B %d, %Y')}")
    y -= 30

    # Start checklist content
    p.setFont("Helvetica", 12)
    current_section = None
    item_index = 0
    
    for item in checklist_items:
        if y < 80:  # Check if we need a new page
            p.showPage()
            y = height - 50
            p.setFont("Helvetica", 12)
        
        if item.startswith('##SECTION##'):
            # Section header
            current_section = item.replace('##SECTION##', '').strip()
            p.setFont("Helvetica-Bold", 14)
            p.drawString(50, y, current_section)
            p.setFont("Helvetica", 12)
            y -= 25
        else:
            # Checklist item
            clean_item = item.replace('[ ]', '').strip()
            
            # Check if this item is checked
            checkbox_id = f"item-{item_index + 1}"
            is_checked = checkbox_states.get(checkbox_id, False)
            
            # Draw checkbox
            p.rect(50, y-3, 8, 8, stroke=1, fill=0)
            
            # Draw checkmark if checked
            if is_checked:
                p.setFont("Helvetica-Bold", 10)
                p.drawString(52, y-1, "✓")
                p.setFont("Helvetica", 12)
            
            # Draw item text with proper wrapping
            text = clean_item
            max_width = width - 120  # Leave space for checkbox and margins
            
            # Simple text wrapping
            words = text.split()
            lines = []
            current_line = ""
            
            for word in words:
                test_line = current_line + " " + word if current_line else word
                if p.stringWidth(test_line, "Helvetica", 12) <= max_width:
                    current_line = test_line
                else:
                    if current_line:
                        lines.append(current_line)
                    current_line = word
            
            if current_line:
                lines.append(current_line)
            
            # Draw the lines
            for line in lines:
                p.drawString(70, y, line)
                y -= 18
                if y < 80:  # Check if we need a new page
                    p.showPage()
                    y = height - 50
                    p.setFont("Helvetica", 12)
            
            y -= 8  # Extra space between items
            item_index += 1

    p.save()
    buffer.seek(0)

    response = make_response(send_file(
        buffer,
        mimetype='application/pdf',
        download_name=f'{checklist.title.replace(" ", "_")}_checklist.pdf',
        as_attachment=True
    ))
    return response


@main.route('/delete_checklist/<int:checklist_id>', methods=['DELETE'])
@login_required
def delete_checklist(checklist_id):
    try:
        checklist = Checklist.query.filter_by(id=checklist_id, user_id=current_user.id).first()
        if not checklist:
            return jsonify({'success': False, 'error': 'Checklist not found'})
        
        db.session.delete(checklist)
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Checklist deleted successfully'})
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)})



