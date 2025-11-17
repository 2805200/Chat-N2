from flask import Flask, render_template

app = Flask(__name__)

@app.get('/')
def home():
    return "Livia linda!!!!"

@app.get('/login')
def login():
    return render_template('login.html')

if __name__== '__main__':
    app.run(debug=True)