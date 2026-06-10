from flask import Flask, render_template, request
import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/alert', methods=['POST'])
def alert():
    name = request.form['name']
    emergency = request.form['emergency']
    lat = request.form['lat']
    lon = request.form['lon']

    db = get_db()
    cursor = db.cursor()
    try:
        cursor.execute(
            "INSERT INTO alerts (name, emergency_type, latitude, longitude) VALUES (%s,%s,%s,%s)",
            (name, emergency, lat, lon)
        )
        db.commit()
        return render_template("success.html", name=name)
    except Exception as e:
        db.rollback()
        return f"DB Error: {e}", 500
    finally:
        cursor.close()
        db.close()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)