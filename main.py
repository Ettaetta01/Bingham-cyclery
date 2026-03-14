from datetime import date

from kivy.lang import Builder
from kivy.metrics import dp
from kivy.uix.image import AsyncImage
from kivymd.app import MDApp
from kivymd.toast import toast
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel

from services.data_store import DataStore

KV = '''
#:import dp kivy.metrics.dp

MDScreenManager:
    id: screen_manager

    MDScreen:
        name: "welcome"
        MDBoxLayout:
            orientation: "vertical"
            padding: dp(16)
            spacing: dp(12)

            MDTopAppBar:
                title: "Welcome & Login"
                elevation: 1

            MDCard:
                orientation: "vertical"
                padding: dp(14)
                spacing: dp(10)
                radius: [18, 18, 18, 18]
                md_bg_color: "#F7F7F7"

                MDLabel:
                    text: "Bingham Cyclery"
                    halign: "center"
                    font_style: "H5"
                    bold: True

                MDLabel:
                    text: "eBike Program"
                    halign: "center"
                    theme_text_color: "Secondary"

                Widget:
                    size_hint_y: None
                    height: dp(6)

                AsyncImage:
                    source: "https://images.pexels.com/photos/100582/pexels-photo-100582.jpeg"
                    size_hint_y: None
                    height: dp(190)
                    allow_stretch: True
                    keep_ratio: False

                MDRaisedButton:
                    text: "Sign in with Google"
                    icon: "google"
                    pos_hint: {"center_x": .5}
                    size_hint_x: 1

                MDTextField:
                    id: email_field
                    hint_text: "Username / Email"
                    mode: "rectangle"
                    helper_text: "Work email"
                    helper_text_mode: "on_focus"

                MDRaisedButton:
                    text: "Continue"
                    size_hint_x: 1
                    on_release: app.go_to("fleet")

    MDScreen:
        name: "fleet"
        MDBoxLayout:
            orientation: "vertical"
            padding: dp(12)
            spacing: dp(8)

            MDTopAppBar:
                title: "Fleet Home"
                left_action_items: [["arrow-left", lambda x: app.go_to("welcome")]]
                elevation: 1

            MDTextField:
                hint_text: "Search bikes..."
                mode: "rectangle"

            MDLabel:
                text: "Filter: Available (12)"
                theme_text_color: "Secondary"
                adaptive_height: True

            ScrollView:
                MDBoxLayout:
                    id: fleet_list
                    orientation: "vertical"
                    spacing: dp(8)
                    adaptive_height: True

    MDScreen:
        name: "bike_detail"
        MDBoxLayout:
            orientation: "vertical"
            padding: dp(12)
            spacing: dp(10)

            MDTopAppBar:
                title: "Bike Detail"
                left_action_items: [["arrow-left", lambda x: app.go_to("fleet")]]
                elevation: 1

            AsyncImage:
                source: "https://images.pexels.com/photos/100582/pexels-photo-100582.jpeg"
                size_hint_y: None
                height: dp(220)
                allow_stretch: True
                keep_ratio: False

            MDGridLayout:
                cols: 3
                adaptive_height: True
                spacing: dp(8)
                size_hint_y: None
                height: self.minimum_height

                MDCard:
                    padding: dp(10)
                    radius: [12, 12, 12, 12]
                    MDLabel:
                        text: "Battery\n80%"
                        halign: "center"

                MDCard:
                    padding: dp(10)
                    radius: [12, 12, 12, 12]
                    MDLabel:
                        text: "Estimated\n20 miles"
                        halign: "center"

                MDCard:
                    padding: dp(10)
                    radius: [12, 12, 12, 12]
                    MDLabel:
                        text: "Current\nLocation"
                        halign: "center"

            MDCard:
                orientation: "vertical"
                padding: dp(12)
                radius: [12, 12, 12, 12]
                MDLabel:
                    text: "Current Location: Building A Rack"
                    adaptive_height: True

            MDRaisedButton:
                text: "Register / Rent Bike"
                size_hint_x: 1

            MDRaisedButton:
                text: "Report an Issue"
                size_hint_x: 1
                md_bg_color: app.theme_cls.error_color
                on_release: app.go_to("service")

    MDScreen:
        name: "service"
        MDBoxLayout:
            orientation: "vertical"
            padding: dp(12)
            spacing: dp(8)

            MDTopAppBar:
                title: "Service Request Form"
                left_action_items: [["arrow-left", lambda x: app.go_to("bike_detail")]]
                elevation: 1

            MDCard:
                orientation: "vertical"
                padding: dp(10)
                spacing: dp(8)
                radius: [12, 12, 12, 12]

                MDLabel:
                    text: "Report Issue"
                    halign: "center"
                    bold: True
                    adaptive_height: True

                MDTextField:
                    id: issue_type_field
                    hint_text: "Issue Type (Flat Tire, Brakes, Motor...)"
                    mode: "rectangle"

                MDTextField:
                    id: issue_desc_field
                    hint_text: "Description of problem"
                    mode: "rectangle"
                    multiline: True
                    max_height: dp(120)

                MDCard:
                    size_hint_y: None
                    height: dp(80)
                    style: "outlined"
                    radius: [12, 12, 12, 12]
                    MDLabel:
                        text: "Photo Upload"
                        halign: "center"

                MDRaisedButton:
                    text: "Report Issue"
                    size_hint_x: 1
                    on_release: app.submit_issue(issue_type_field.text, issue_desc_field.text)

    MDScreen:
        name: "impact"
        MDBoxLayout:
            orientation: "vertical"
            padding: dp(12)
            spacing: dp(8)

            MDTopAppBar:
                title: "Impact Dashboard"
                left_action_items: [["arrow-left", lambda x: app.go_to("service")]]
                elevation: 1

            MDGridLayout:
                cols: 2
                spacing: dp(8)
                size_hint_y: None
                height: dp(110)

                MDCard:
                    md_bg_color: "#37474F"
                    radius: [12, 12, 12, 12]
                    MDLabel:
                        text: "Total Miles\nRidden\n1,240 mi"
                        halign: "center"
                        theme_text_color: "Custom"
                        text_color: "white"

                MDCard:
                    md_bg_color: "#37474F"
                    radius: [12, 12, 12, 12]
                    MDLabel:
                        text: "CO2 Saved\n50 kg"
                        halign: "center"
                        theme_text_color: "Custom"
                        text_color: "white"

            MDCard:
                orientation: "vertical"
                padding: dp(10)
                spacing: dp(6)
                radius: [12, 12, 12, 12]
                size_hint_y: None
                height: dp(170)

                MDLabel:
                    text: "Rides per Week"
                    adaptive_height: True

                MDBoxLayout:
                    spacing: dp(8)
                    size_hint_y: None
                    height: dp(90)
                    canvas.before:
                        Color:
                            rgba: 0.95, 0.95, 0.95, 1
                        Rectangle:
                            pos: self.pos
                            size: self.size

                    MDProgressBar:
                        value: 65
                    MDProgressBar:
                        value: 75
                    MDProgressBar:
                        value: 82
                    MDProgressBar:
                        value: 70
                    MDProgressBar:
                        value: 52

            MDCard:
                orientation: "vertical"
                padding: dp(10)
                radius: [12, 12, 12, 12]
                MDLabel:
                    text: "Top Riders Leaderboard\n1. Alex M. - 150 mi\n2. Jamie L. - 120 mi\n3. Chris P. - 100 mi"
                    adaptive_height: True
'''


class BinghamCycleryApp(MDApp):
    def build(self):
        self.title = "Bingham Cyclery"
        self.data_store = DataStore()
        self.state = self.data_store.load()

        self.theme_cls.theme_style = "Light"
        self.theme_cls.primary_palette = "Blue"

        root = Builder.load_string(KV)
        self._populate_fleet(root)
        return root

    def _populate_fleet(self, root):
        fleet_box = root.get_screen("fleet").ids.fleet_list
        bikes = [
            ("Bike #04", "Available", "#2E7D32"),
            ("Bike #03", "Rented", "#C62828"),
            ("Bike #02", "Available", "#2E7D32"),
            ("Bike #01", "Rented", "#C62828"),
            ("Bike #05", "Available", "#2E7D32"),
        ]

        for name, status, color in bikes:
            card = MDCard(
                orientation="horizontal",
                padding=dp(8),
                spacing=dp(8),
                radius=[12, 12, 12, 12],
                size_hint_y=None,
                height=dp(86),
                on_release=lambda *_: self.go_to("bike_detail"),
                ripple_behavior=True,
            )
            thumb = AsyncImage(
                source="https://images.pexels.com/photos/100582/pexels-photo-100582.jpeg",
                size_hint=(None, None),
                size=(dp(72), dp(72)),
                allow_stretch=True,
                keep_ratio=False,
            )
            text_col = MDCard(
                orientation="vertical",
                elevation=0,
                md_bg_color=(0, 0, 0, 0),
            )
            text_col.add_widget(MDLabel(text=name, bold=True, adaptive_height=True))
            text_col.add_widget(
                MDLabel(
                    text=f"• {status}",
                    theme_text_color="Custom",
                    text_color=color,
                    adaptive_height=True,
                )
            )
            arrow = MDLabel(text="›", halign="right", valign="middle")
            card.add_widget(thumb)
            card.add_widget(text_col)
            card.add_widget(arrow)
            fleet_box.add_widget(card)

    def go_to(self, screen_name: str):
        self.root.current = screen_name

    def submit_issue(self, issue_type: str, notes: str):
        issue_type = issue_type or "General"
        notes = notes or "No additional notes"
        self.data_store.add_service_request(date.today().isoformat(), issue_type, notes)
        toast("Issue submitted")
        self.go_to("impact")


if __name__ == "__main__":
    BinghamCycleryApp().run()
