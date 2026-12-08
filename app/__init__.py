from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from dotenv import load_dotenv
import os


app = Flask(__name__)
app.config.from_object(Config)


# Load environment variables from the .env file
load_dotenv()

# secret key
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')

# db configurations
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DB_URI')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
bcrypt = Bcrypt(app)


# template filter to format card numbers, e.g. 1234-5678-9012-3456
@app.template_filter('insert_hyphens')
def insert_hyphens(card_number):
    card_number = str(card_number)
    return '-'.join(card_number[i:i + 4] for i in range(0, len(card_number), 4))


from app.routes.root import *
from app.routes.user import *
from app.models.user import *