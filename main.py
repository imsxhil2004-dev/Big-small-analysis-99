
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from collections import Counter
import requests
from urllib.parse import urlparse

class Analyzer(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=12
        )

        layout.add_widget(Label(
            text="BIG SMALL ANALYZER",
            font_size=24
        ))

        self.url = TextInput(
            hint_text="Paste game URL here",
            multiline=False,
            size_hint_y=None,
            height=55
        )
        layout.add_widget(self.url)

        check = Button(
            text="CHECK WEBSITE",
            size_hint_y=None,
            height=50
        )
        check.bind(on_press=self.check_url)
        layout.add_widget(check)

        self.numbers = TextInput(
            hint_text="Numbers: 2,5,7,1,9",
            multiline=False,
            size_hint_y=None,
            height=55
        )
        layout.add_widget(self.numbers)

        analyze = Button(
            text="ANALYZE RESULTS",
            size_hint_y=None,
            height=50
        )
        analyze.bind(on_press=self.analyze)
        layout.add_widget(analyze)

        self.output = Label(text="Welcome!")
        layout.add_widget(self.output)

        return layout

    def check_url(self, instance):
        url = self.url.text.strip()
        parsed = urlparse(url)

        if parsed.scheme != "https" or not parsed.hostname:
            self.output.text = "Enter a valid HTTPS URL"
            return

        try:
            r = requests.get(
                url,
                timeout=10,
                headers={"User-Agent": "Mozilla/5.0"}
            )
            self.output.text = (
                f"Website status: {r.status_code}\n"
                f"Page size: {len(r.content)} bytes\n"
                "Basic website check complete"
            )
        except requests.RequestException:
            self.output.text = "Website could not be reached"

    def analyze(self, instance):
        try:
            nums = [
                int(x.strip())
                for x in self.numbers.text.split(",")
            ]

            if not nums or any(n < 0 or n > 9 for n in nums):
                raise ValueError

            freq = Counter(nums)
            big = sum(n >= 5 for n in nums)
            small = len(nums) - big

            self.output.text = (
                f"BIG: {big}\n"
                f"SMALL: {small}\n"
                f"BIG: {big/len(nums)*100:.1f}%\n"
                f"SMALL: {small/len(nums)*100:.1f}%\n"
                f"ODD: {sum(n%2 for n in nums)}\n"
                f"EVEN: {sum(n%2==0 for n in nums)}\n"
                f"FREQUENCY: {dict(freq)}"
            )
        except ValueError:
            self.output.text = "Enter valid numbers from 0 to 9"

Analyzer().run()
