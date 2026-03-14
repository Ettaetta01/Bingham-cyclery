import json
from pathlib import Path
from typing import Any, Dict

from models import ModelEncoder
from sample_data import (
    DEFAULT_ANNOUNCEMENTS,
    DEFAULT_METRICS,
    DEFAULT_PROGRAM,
    DEFAULT_RIDER,
    DEFAULT_SAFETY_RESOURCES,
    DEFAULT_SERVICE_EVENTS,
    DEFAULT_SERVICE_HISTORY,
)


class DataStore:
    def __init__(self, file_path: str = "data/app_state.json"):
        self.path = Path(file_path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def _default_state(self) -> Dict[str, Any]:
        return {
            "rider": ModelEncoder.to_dict(DEFAULT_RIDER),
            "program": ModelEncoder.to_dict(DEFAULT_PROGRAM),
            "service_history": [ModelEncoder.to_dict(x) for x in DEFAULT_SERVICE_HISTORY],
            "service_events": [ModelEncoder.to_dict(x) for x in DEFAULT_SERVICE_EVENTS],
            "safety_resources": [ModelEncoder.to_dict(x) for x in DEFAULT_SAFETY_RESOURCES],
            "announcements": [ModelEncoder.to_dict(x) for x in DEFAULT_ANNOUNCEMENTS],
            "metrics": ModelEncoder.to_dict(DEFAULT_METRICS),
            "maintenance_reminders": [
                "Inspect tire pressure weekly",
                "Charge battery indoors at room temperature",
                "Monthly brake response check",
            ],
        }

    def load(self) -> Dict[str, Any]:
        if not self.path.exists():
            state = self._default_state()
            self.save(state)
            return state

        with self.path.open("r", encoding="utf-8") as f:
            return json.load(f)

    def save(self, state: Dict[str, Any]) -> None:
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(state, f, indent=2)

    def add_service_request(self, date: str, service_type: str, notes: str) -> None:
        state = self.load()
        state["service_history"].append(
            {
                "date": date,
                "service_type": f"Requested: {service_type}",
                "notes": notes,
            }
        )
        self.save(state)
