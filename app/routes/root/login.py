from app import app,bycrpt
from flask import render_template,request, redirect, url_for, flash, session
from app.models.user import User


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        # Retrive the user email from the db
        user = User.query.filter_by(email=email).first()
        
        #check for password
        if user and bycrpt.check_password_hash(user.password, password):
            # Store user_id and card number in session
            session['user_id'] = user.id

            flash('Login Successfull', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid email or password', 'danger')
            return redirect(url_for('login'))
    return render_template('root/login.html')