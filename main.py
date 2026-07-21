from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout

class MyApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical")
        layout.add_widget(Label(text="Halo Dari Online Builder"))
        layout.add_widget(Button(text="Tombol Keren"))
        return layout

MyApp().run()
