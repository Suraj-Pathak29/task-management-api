from flask import Blueprint , abort , request , jsonify 
from python.db import add_task_db , get_all_tasks_db , get_task_by_id_db , delete_task_by_id_db , mark_task_completed_db

tasks_bp = Blueprint("tasks" , __name__)


@tasks_bp.route("/tasks" , methods = ["GET"])
def get_all_task():
    task = get_all_tasks_db()
    return jsonify(task),200


@tasks_bp.route("/tasks/<int:task_id>" , methods = ["GET"])
def get_single_task(task_id):
    task = get_task_by_id_db(task_id)
    if task is None:
        abort(404)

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
        return jsonify({"error":"title must be string"}),400
    
    #check business rule logic
    if not data['title'].strip():
        return jsonify({"error":"field cannot be empty"}),400
    
    #db insert
    add_task_db(data['title'].strip())
    return({"message":"task created successfully","title":data['title']}),201


@tasks_bp.route("/tasks/<int:task_id>" , methods = ["DELETE"])
def delete_task(task_id):
    deleted = delete_task_by_id_db(task_id)
    if not deleted:
        return abort(404)
    
    return jsonify({"message":"Record deleted successfully"}),200


@tasks_bp.route("/tasks/<int:task_id>/complete"  ,methods = ["PATCH"])
def mark_task_completed(task_id):
    updated = mark_task_completed_db(task_id)
    if not updated:
        abort(404)

    return jsonify({"message":"task marked as completed"}),200