import os

import certifi
from dotenv import load_dotenv
from sqlalchemy.pool import NullPool

load_dotenv()


class Config:
    # Debug stays off unless you set FLASK_DEBUG=1 in your local .env
    DEBUG = os.getenv('FLASK_DEBUG') == '1'
    # Open and close a database connection per request, which suits serverless
    SQLALCHEMY_ENGINE_OPTIONS = {'poolclass': NullPool}
    # TiDB Cloud requires a secure connection
    if 'tidbcloud' in (os.getenv('DB_URI') or ''):
        SQLALCHEMY_ENGINE_OPTIONS['connect_args'] = {'ssl': {'ca': certifi.where()}}
