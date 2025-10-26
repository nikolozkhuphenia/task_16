from flask import Flask, url_for, redirect, jsonify, render_template

app = Flask(__name__)

DATA = {
    "user": {
        "id": 42,
        "name": "ninja",
        "email": "ninja@example.com",
        "roles": ["admin", "ninja"]
    },
    "project": {
        "name": "ninja-project",
        "created_at": "2025-10-26"
    }
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route('/add/<int:a>/<int:b>/<int:c>/<int:d>')
def add(a,b,c,d):
    return f"{a * b * c *d}"

@app.route('/go_home')
def go_home():
    return redirect(url_for('index'))

@app.route('/post')
def post():
    return jsonify(DATA)

@app.route('/hello/<name>')
def hello(name):
    return f"<h2>Hello, {name}</h2>"

@app.errorhandler(404)
def page_not_found(e):
    return f"there is no such page"

if __name__ == '__main__':
    app.run(debug=False)