from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
class MyApp(App):
 def build(self):
  l=BoxLayout(orientation='vertical')
  l.add_widget(Label(text='Halo Dunia!'))
  l.add_widget(Button(text='Tombol Keren'))
  return l
if __name__=='__main__':
 MyApp().run()
