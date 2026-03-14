from datetime import date

from kivy.lang import Builder
from kivy.properties import StringProperty
from kivymd.app import MDApp
from kivymd.toast import toast
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.tab import MDTabsBase

from services.data_store import DataStore

KV = '''
MDScreen:
    MDBoxLayout:
        orientation: "vertical"

        MDTopAppBar:
            title: "Bingham Cyclery"
            elevation: 2

        MDTabs:
            id: tabs

<TabPanel>
    orientation: "vertical"
    ScrollView:
        MDBoxLayout:
            orientation: "vertical"
            adaptive_height: True
            spacing: "10dp"
            padding: "12dp"
            MDLabel:
                text: root.content
                adaptive_height: True
                theme_text_color: "Primary"
'''


class TabPanel(MDBoxLayout, MDTabsBase):
    title = StringProperty("")
    content = StringProperty("")


class BinghamCycleryApp(MDApp):
    def build(self):
        self.title = "Bingham Cyclery"
        self.data_store = DataStore()
        self.state = self.data_store.load()

        self.theme_cls.theme_style = "Light"
        self.theme_cls.primary_palette = "Green"

        root = Builder.load_string(KV)
        tabs = root.ids.tabs

        for tab_title, body in self._generate_tab_content().items():
            tabs.add_widget(TabPanel(title=tab_title, content=body))

        return root

    def _generate_tab_content(self):
        rider = self.state["rider"]
        bike = rider["bike"]
        program = self.state["program"]

        rider_text = (
            f"Rider: {rider['name']}\\n"
            f"Email: {rider['email']}\\n"
            f"Employer: {rider['employer']}\\n\\n"
            "Bike Details\\n"
            f"- Make: {bike['make']}\\n"
            f"- Model: {bike['model']}\\n"
            f"- Serial: {bike['serial']}\\n"
            f"- Battery: {bike['battery_type']}"
        )

        program_text = (
            f"Employer Hub: {program['employer_name']}\\n\\n"
            f"Overview:\\n{program['overview']}\\n\\n"
            "Included:\\n"
            + "\\n".join([f"- {item}" for item in program["included_items"]])
            + f"\\n\\nEnrollment Status: {program['enrollment_status']}"
            + f"\\nParticipation: {program['participation_percent']}%"
        )

        service_lines = ["Upcoming Service Events:"]
        for e in self.state["service_events"]:
            service_lines.append(f"- {e['date']} @ {e['location']}: {e['summary']}")

        service_lines.append("\\nService History:")
        for h in self.state["service_history"]:
            service_lines.append(f"- {h['date']} | {h['service_type']} | {h['notes']}")

        service_lines.append("\\nReminders:")
        for reminder in self.state["maintenance_reminders"]:
            service_lines.append(f"- {reminder}")

        safety_lines = [
            "Safety & Education Resources:",
            *[f"- {r['title']} ({r['kind']})" for r in self.state["safety_resources"]],
            "\\nPre-Ride Safety Checks:",
            "- Brakes responsive",
            "- Tire pressure in safe range",
            "- Lights and bell working",
            "- Battery seated and charged",
            "\\nBattery Best Practices:",
            "- Avoid full depletion regularly",
            "- Store between 20-25°C when possible",
            "- Use official charger only",
        ]

        comms_lines = ["Announcements:"]
        for a in self.state["announcements"]:
            comms_lines.append(f"- {a['date']} | {a['title']}: {a['message']}")

        metrics = self.state["metrics"]
        tracking_text = (
            "Tracking & Incentives\\n\\n"
            f"Miles Logged: {metrics['total_miles']}\\n"
            f"CO2 Saved: {metrics['co2_saved_kg']} kg\\n"
            f"Incentive Points: {metrics['incentive_points']}\\n\\n"
            "Tip: Submit weekly rides to boost points and unlock rewards."
        )

        return {
            "Profile": rider_text,
            "Program": program_text,
            "Service": "\\n".join(service_lines),
            "Safety": "\\n".join(safety_lines),
            "Comms": "\\n".join(comms_lines),
            "Tracking": tracking_text,
        }

    def request_service(self, service_type: str, notes: str):
        self.data_store.add_service_request(date.today().isoformat(), service_type, notes)
        toast("Service request submitted")


if __name__ == "__main__":
    BinghamCycleryApp().run()
