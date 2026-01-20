from flask import Flask , jsonify
from python.db import  create_tasks_table
from routes.Task import tasks_bp

app = Flask(__name__)

create_tasks_table()
app.register_blueprint(tasks_bp)

@app.errorhandler(400)
def bad_request(error):
    return jsonify({"status":"error",
                    "message":"bad request"
                    }),400

@app.errorhandler(404)
def not_found(error):
    return jsonify({"status":"error",
                    "message":"Resource not found"
                    })

@app.route("/")
def home():
    return "Task api is running"

if __name__ == "__main__":
    app.run(debug = True)