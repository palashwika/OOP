class Vehicle:

    #init method
    def __init__(self, max_speed, mileage):

        #bind the arguments
        self.max_speed=max_speed
        self.mileage=mileage


modelX=Vehicle(200,140)

print("Model Max Speed: " ,modelX.max_speed)
print("Model Max Mileage: " ,modelX.mileage)