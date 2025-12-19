# make class
class Vehicle:
    type = "Vehicle"
    def __init__(self, max_speed, mileage):
      self.max_speed = max_speed
      self.mileage = mileage
modelX = Vehicle(240, 18)
modelY = Vehicle(120, 9)
print("Model Max Speed:",modelX.max_speed)
print("Model Mileage:", modelX.mileage)
print(modelX.type)
print("Model Max Speed:",modelY.max_speed)
print("Model Mileage:", modelY.mileage)
print(modelY.type)