import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import ObjectProperty

kivy.require('2.3.1')


class MyView(BoxLayout):
    label1 = ObjectProperty(None)
    answer = ObjectProperty(None)

    def __init__(self):
        super(MyView,self).__init__()
    
    def check_result(self):
        if self.answer.text=="oui":
            self.label1.text="tu as mis oui"
            self.label1.color=(0, 0.94, 0.04, 1) 
        else: 
            self.label1.text="tu as mis " + self.answer.text
            self.label1.color=(0.15, 0.04, 0.57, 1)


class Myapp_test1(App): # le .kv doit avoir ce nom
    def build (self):
        return MyView()
     

myApp=Myapp_test1()
myApp.run()