from flask import Flask
from python.db import  create_tasks_table
from routes.Task import tasks_bp

app = Flask(__name__)

create_tasks_table()
app.register_blueprint(tasks_bp)

@app.route("/")
def home():
    return "Task api is running"

if __name__ == "__main__":
    app.run(debug = True)