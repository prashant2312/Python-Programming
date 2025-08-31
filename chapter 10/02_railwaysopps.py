import os

class RailwayForm:
    formType="RailwayForm"
    def printData(self):
        print(f"Name is {self.Name}")
        print(f"Train name is {self.Train}")


harryApplication=RailwayForm()
harryApplication.Name="Harry"
harryApplication.Train="Rajdhani Expess"

harryApplication.printData()