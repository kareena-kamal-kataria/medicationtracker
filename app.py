from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS medicines(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        dosage TEXT,
        time TEXT,
        meal TEXT,
        stock INTEGER,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    conn = get_db()
    medicines = conn.execute("SELECT * FROM medicines").fetchall()
    conn.close()
    return render_template("index.html", medicines=medicines)

@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    dosage = request.form["dosage"]
    time = request.form["time"]
    meal = request.form["meal"]
    stock = request.form["stock"]

    conn = get_db()
    conn.execute(
        "INSERT INTO medicines (name,dosage,time,meal,stock,status) VALUES (?,?,?,?,?,?)",
        (name, dosage, time, meal, stock, "Pending")
    )
    conn.commit()
    conn.close()

    return redirect("/")

@app.route("/taken/<int:id>")
def taken(id):

    conn = get_db()

    conn.execute(
        "UPDATE medicines SET status='Taken', stock = stock - 1 WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")
@app.route("/delete/<int:id>")
def delete(id):

    conn = sqlite3.connect("database.db")

    conn.execute("DELETE FROM medicines WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)