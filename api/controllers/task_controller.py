from typing import Optional

from api.schemas.task_schema import TaskFilterDTO
from dal.Repositories.task_respository import TaskRepository

class TaskController:
	def __init__(self):
		self.repo = TaskRepository()

	# GetAll
	def get_all_tasks(self, filters : Optional[TaskFilterDTO] = None):
		done_filter = filters.done if filters else None
		return self.repo.get_all(done_filter)