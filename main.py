from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

class BruutexApp(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        layout.add_widget(Label(
            text="BRUUTEX GUILD GLORY",
            font_size=25
        ))

        self.guild = TextInput(
            hint_text="Enter Guild / Clan UID",
            multiline=False,
            size_hint_y=None,
            height=50
        )
        layout.add_widget(self.guild)

        layout.add_widget(Button(
            text="SAVE GUILD SETTINGS",
            on_press=self.save
        ))

        layout.add_widget(Button(
            text="START ENGINE"
        ))

        layout.add_widget(Button(
            text="STOP ENGINE"
        ))

        self.status = Label(text="Engine: STOPPED")
        layout.add_widget(self.status)

        return layout

    def save(self, instance):
        self.status.text = "Guild UID Saved"

BruutexApp().run()
