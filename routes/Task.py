from flask import Blueprint , abort , request , jsonify 
from python.db import add_task_db , get_all_tasks_db

tasks_bp = Blueprint("tasks" , __name__)


@tasks_bp.route("/tasks" , methods = ["GET"])
def get_all_task():
    task = get_all_tasks_db()
    return jsonify(task),200




@tasks_bp.route("/tasks" , methods = ["POST"])
def create_task():
    data = request.get_json()

    #check json exist
    if not data:
        abort(400)
    
    #check required fields
    if 'title' not in data:
        return jsonify({"error":"title is required"}),400
    
    #check type validation
    if not isinstance(data['title'] , str):
        return jsonify({"Error":"title must be string"}),400
    
    #check business rule logic
    if not data['title'].strip():
        return jsonify({"error":"field cannot be empty"}),400
    
    #db insert
    add_task_db(data['title'].strip())
    return({"message":"task validated successfully","title":data['title']}),201


