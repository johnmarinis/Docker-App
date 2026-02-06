from flask import render_template, request, send_from_directory
from models import Users
from app import app
from prime import slow_prime, random_number

@app.route('/css/<path:path>')
def send_css(path):
    return send_from_directory('css', path)

@app.route('/img/<path:path>')
def send_img(path):
    return send_from_directory('img', path)

@app.route('/healthcheck')
def healthcheck():
    return 'OK'

@app.route('/')
def index():
    return render_template('index.html', message='Hello World!')

@app.route('/users')
def users():
    users = Users.query.all()
    return render_template('users.html', users=users)

@app.route('/prime')
def prime():
    number = random_number()
    prime = slow_prime(number)
    return render_template('prime.html', number=number, prime=prime)