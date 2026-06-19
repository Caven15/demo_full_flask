from typing import Optional

from pydantic import BaseModel, Field

class TaskFilterDTO(BaseModel):
	"""DTO  pour valider les filtres sur GET /api/tasks"""

	done : Optional[bool] = Field(
		default=None,
		description="Filtrer par statut (true = terminés, false = en cours...)"
	)