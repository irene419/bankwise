import random

from flask import render_template, request, flash, redirect, url_for, session

from app import app, bcrypt, db
from app.models.user.user import User


@app.route('/register', methods=['GET', 'POST'])
def register_page():
    if request.method == 'POST':
        full_name = request.form.get('full_name')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        # Perform validation
        # check if passwords match
        if password != confirm_password:
            flash('Passwords do not match', 'danger')
            return redirect(url_for('register_page'))
        if len(password) < 8:
            flash('Password must be at least 8 characters long', 'danger')
            return redirect(url_for('register_page'))

        # check if email already exists
        user = User.query.filter_by(email=email).first()
        if user:
            flash('Please log in', 'danger')
            return redirect(url_for('login'))

        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

        # generate a card number
        card_number = ''.join([str(random.randint(0, 9)) for _ in range(16)])
        formatted_card_number = '_'.join(
            [card_number[i:i + 4] for i in range(0, len(card_number), 4)]
        )

        # create a user
        new_user = User(
            full_name=full_name,
            email=email,
            password=hashed_password,
            card_number=card_number,
        )
        db.session.add(new_user)
        db.session.commit()

        # store user_id and card number in session
        session['user_id'] = new_user.id
        session['card_number'] = formatted_card_number

        flash('Registration Successful. Welcome to our Banking Application', 'success')
        return redirect(url_for('dashboard'))

    return render_template('root/register.html')