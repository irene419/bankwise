# BankWise

A full-stack banking web app built with Flask and MySQL. Users can register, log in, deposit money, transfer funds to other users, buy airtime, view their transaction history, and download PDF receipts.

> **Note:** This is a learning project. It uses no real money or real card numbers. Card numbers are randomly generated when an account is created.

## Features

- User registration and login with hashed passwords (Flask-Bcrypt)
- Session-based authentication with logout
- Dashboard showing balance and card details
- Deposit money into an account
- Transfer money between users, with validation (sufficient funds, valid recipient, no self-transfer)
- Airtime recharge with a 10% discount
- Transaction history (debits and credits, newest first)
- PDF receipt generation and download for transfers
- Secrets kept out of the code with environment variables

## Tech Stack

- **Backend:** Python, Flask, Flask-SQLAlchemy, Flask-Bcrypt
- **Database:** MySQL (PyMySQL driver)
- **Frontend:** HTML, CSS, JavaScript, Bootstrap, Jinja2 templates
- **PDF receipts:** pdfkit and wkhtmltopdf
- **Configuration:** python-dotenv

## Screenshots

<!-- Add 2 to 4 screenshots here, for example: -->
<!-- ![Dashboard](screenshots/dashboard.png) -->

## Getting Started

These steps are for Ubuntu or WSL.

### 1. Clone the repository

```bash
git clone https://github.com/irene419/bankwise.git
cd bankwise
```

### 2. Create a virtual environment and install dependencies

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Install wkhtmltopdf (for PDF receipts)

```bash
sudo apt update
sudo apt install -y wkhtmltopdf
```

### 4. Set up MySQL

Make sure MySQL is installed and running, then create the database:

```sql
CREATE DATABASE full_stack_bank_application;
```

### 5. Configure environment variables

Copy the example file and fill in your own values:

```bash
cp .env.example .env
```

```
SECRET_KEY=your_long_random_string
DB_URI=mysql+pymysql://USER:PASSWORD@localhost/full_stack_bank_application
```

Generate a secret key with:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

If your password contains special characters (like `!`), URL-encode them in `DB_URI` (for example, `!` becomes `%21`).

### 6. Create the database tables

```bash
python
```

```python
from app import app, db
app.app_context().push()
db.create_all()
exit()
```

### 7. Run the app

```bash
python run.py
```

Open http://127.0.0.1:5000 in your browser.

## Project Structure

```
app/
├── models/        # User and Transaction models
├── routes/
│   ├── root/      # Public pages (home, about, login, register...)
│   └── user/      # Logged-in pages (dashboard, deposit, transfer...)
├── static/        # CSS, JavaScript, images
└── templates/     # Jinja2 HTML templates
config.py
run.py
```



## Author

Irene Chelangat - [GitHub](https://github.com/irene419)
