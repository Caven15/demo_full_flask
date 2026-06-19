from typing import Optional

from dal.database import get_db
from dal.models.task import Task

class TaskRepository:

	# GetAll
	def get_all(self, done_filter : Optional[bool] = None):
		with get_db() as db:
			query = db.query(Task)
			if done_filter is not None:
				query = query.filter(Task.done == done_filter)

			tasks = query.order_by(Task.id.desc()).all()

			# Conversion en dictionnaire AVANT de sortir de mon contexte
			return [
				{
					"id" : task.id,
					"titre" : task.titre,
					"description" : task.description,
					"done" : task.done,
					"created_at" : task.created_at.isoformat(),
					"updated_at" : task.updated_at.isoformat(),
				}
				for task in tasks
			]

	# GetById
	def get_by_id(self, task_id):
		with get_db() as db:
			return db.query(Task,).filter(Task.id == task_id).first()