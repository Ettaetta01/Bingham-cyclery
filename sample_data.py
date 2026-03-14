from models import (
    Announcement,
    Bike,
    ProgramHub,
    RiderProfile,
    SafetyResource,
    ServiceEvent,
    ServiceRecord,
    TrackingMetrics,
)


DEFAULT_RIDER = RiderProfile(
    rider_id="R-001",
    name="Alex Rider",
    email="alex.rider@binghamcyclery.com",
    employer="Trailblaze Corp",
    bike=Bike(
        make="Specialized",
        model="Turbo Vado",
        serial="SPZ-83920-X",
        battery_type="Li-ion 710Wh",
    ),
)

DEFAULT_PROGRAM = ProgramHub(
    employer_name="Trailblaze Corp",
    overview="Employer-sponsored commuting eBike program for employee wellness and low-carbon commuting.",
    included_items=[
        "eBike package with lock and helmet",
        "Quarterly tune-up cadence",
        "Mandatory safety onboarding",
    ],
    enrollment_status="Active",
    participation_percent=68,
)

DEFAULT_SERVICE_HISTORY = [
    ServiceRecord(date="2026-01-10", service_type="Tune-up", notes="Brake adjustment and drivetrain clean"),
    ServiceRecord(date="2026-02-14", service_type="Battery health check", notes="Battery at 97% capacity"),
]

DEFAULT_SERVICE_EVENTS = [
    ServiceEvent(date="2026-03-20", location="HQ Parking Lot A", summary="On-site 15-minute safety and tune checks"),
    ServiceEvent(date="2026-04-18", location="Warehouse Campus", summary="Season prep and tire inspection"),
]

DEFAULT_SAFETY_RESOURCES = [
    SafetyResource(title="Pre-Ride 60-Second Checklist", kind="Checklist", link="app://resources/pre-ride"),
    SafetyResource(title="Battery Charging Best Practices", kind="PDF", link="app://resources/battery-pdf"),
    SafetyResource(title="Urban Riding Safety Basics", kind="Video", link="app://resources/video-urban"),
]

DEFAULT_ANNOUNCEMENTS = [
    Announcement(
        title="March Service Day Reminder",
        message="Bring your bike for free on-site inspection this Friday.",
        date="2026-03-14",
    ),
    Announcement(
        title="Helmet Fit Pop-Up",
        message="Drop in at lunch for quick helmet fit checks.",
        date="2026-03-12",
    ),
]

DEFAULT_METRICS = TrackingMetrics(total_miles=242.4, co2_saved_kg=61.2, incentive_points=185)
