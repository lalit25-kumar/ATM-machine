from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'secret'

# Fixed user credentials and starting balance
USERNAME = 'lalit'
PIN = '5555'
BALANCE = 10000

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    pin = request.form['pin']

    if username == USERNAME and pin == PIN:
        session['username'] = username
        session['balance'] = BALANCE
        return redirect(url_for('dashboard'))
    else:
        return render_template('index.html', error="Invalid username or PIN")

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('home'))
    return render_template('dashboard.html', balance=session['balance'])

@app.route('/deposit', methods=['POST'])
def deposit():
    amount = float(request.form['amount'])
    if amount > 0:
        session['balance'] += amount
    return redirect(url_for('dashboard'))

@app.route('/withdraw', methods=['POST'])
def withdraw():
    amount = float(request.form['amount'])
    if 0 < amount <= session['balance']:
        session['balance'] -= amount
    return redirect(url_for('dashboard'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))

if __name__  == '__main__':
    app.run(debug=True)