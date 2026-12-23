import sqlite3
from flask import Flask, request
app = Flask(__name__)

@app.route("/user")
def user():
    uid = request.args.get("id")
    conn = sqlite3.connect("db.sqlite")
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE id = " + uid + " LIMIT 1") 
    return str(cur.fetchall())
