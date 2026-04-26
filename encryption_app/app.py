from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import cryptogram_Functions as md

app = Flask(__name__)
app.secret_key = "secret123"

encryptions = {
    '1': ("SHA256", md.SHA256),
    '2': ("MD5", md.MD5),
    '3': ("SHA1", md.SHA1),
    '4': ("Blake2s", md.Blake2s),
}

def init_db():
    conn = sqlite3.connect("history.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        message TEXT,
        algorithm TEXT,
        result TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET","POST"])
def home():
    if "user" not in session:
        return redirect("/login")

    result = None

    if request.method == "POST":
        msg = request.form["message"]
        algo = request.form["algorithm"]

        name, func = encryptions[algo]
        result = func(msg)

        conn = sqlite3.connect("history.db")
        cur = conn.cursor()

        cur.execute(
        "INSERT INTO history(username,message,algorithm,result) VALUES(?,?,?,?)",
        (session["user"], msg, name, result))

        conn.commit()
        conn.close()

    return render_template("index.html",
                           encryptions=encryptions,
                           result=result,
                           user=session["user"])

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        conn = sqlite3.connect("history.db")
        cur = conn.cursor()

        cur.execute("INSERT INTO users(username,password) VALUES(?,?)",(u,p))
        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        conn = sqlite3.connect("history.db")
        cur = conn.cursor()

        cur.execute("SELECT * FROM users WHERE username=? AND password=?",(u,p))
        user = cur.fetchone()

        conn.close()

        if user:
            session["user"] = u
            return redirect("/")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)
