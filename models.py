from dataclasses import dataclass, asdict
from typing import List


@dataclass
class Bike:
    make: str
    model: str
    serial: str
    battery_type: str


@dataclass
class RiderProfile:
    rider_id: str
    name: str
    email: str
    employer: str
    bike: Bike


@dataclass
class ProgramHub:
    employer_name: str
    overview: str
    included_items: List[str]
    enrollment_status: str
    participation_percent: int


@dataclass
class ServiceRecord:
    date: str
    service_type: str
    notes: str


@dataclass
class ServiceEvent:
    date: str
    location: str
    summary: str


@dataclass
class SafetyResource:
    title: str
    kind: str
    link: str


@dataclass
class Announcement:
    title: str
    message: str
    date: str


@dataclass
class TrackingMetrics:
    total_miles: float
    co2_saved_kg: float
    incentive_points: int


class ModelEncoder:
    @staticmethod
    def to_dict(obj):
        return asdict(obj)
