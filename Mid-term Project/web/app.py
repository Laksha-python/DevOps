from flask import Flask
import mysql.connector
import time

app = Flask(__name__)


def connect_db():
    while True:
        try:
            conn = mysql.connector.connect(
                host="db",
                user="root",
                password="root",
                database="testdb"
            )
            return conn
        except:
            print("Waiting for DB...")
            time.sleep(3)


@app.route("/")
def home():
    conn = connect_db()
    return "Project Running!!"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)