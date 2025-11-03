class car:
# make="Default"
# model="Default"
# year="Default"

 def __init__(self, make, model, year):
  self.make=make
  self.model=model
  self.year=year

 def describe_car(self):
  print(self.year + " " + self.make + " " + self.model)


car2=car("Toyota", "Corolla", "2020")
car2.describe_car()