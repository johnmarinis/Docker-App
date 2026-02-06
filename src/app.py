from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import toml

app = Flask(__name__)

app.config.from_file("config.toml", load=toml.load)

db_username = app.config['DB_USERNAME']
db_password = app.config['DB_PASSWORD']
db_host = app.config['DB_HOST']
db_name = app.config['DB_NAME']

app.config['SQLALCHEMY_DATABASE_URI'] = f'postgresql://{db_username}:{db_password}@{db_host}/{db_name}'

db = SQLAlchemy(app)

if __name__ == "__main__":

    from views import *

    app.run(host="0.0.0.0", port="5000", debug=True)