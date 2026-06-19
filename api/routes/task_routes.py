from flask import Blueprint, jsonify, request
from pydantic import ValidationError
from api.controllers.task_controller import TaskController
from api.schemas.task_schema import TaskFilterDTO

task_bp = Blueprint("tasks", __name__, url_prefix="/api/tasks")
controller = TaskController()

# @task_bp.get("/")
# def get_all_tasks():
# 	pass

@task_bp.route("/", methods=['GET'])
def get_all_tasks():
	try:
		done_str = request.args.get("done")
		filters = None

		if done_str is not None:
			if done_str.lower() not in ['true', 'false']:
				return jsonify({
					"error" : "Le paramète 'done' doit être tru ou false"
				}), 400
			result_filter = done_str.lower() == "true"
			print("avant")
			filters = TaskFilterDTO(done=result_filter)
			print("après")


		tasks = controller.get_all_tasks(filters)
		return jsonify({
			"data" : tasks,
			"count" : len(tasks),
		}), 200
	except Exception as e:
		return jsonify({"error": str(e)}), 500