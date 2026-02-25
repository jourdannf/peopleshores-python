class Car(object):
    def __init__(self, speed, topSpeed, licensRes):
        self.speed = speed
        self.topSpeed = topSpeed
        self.licensRes = licensRes

    def accelerate(self, amount):
        if (self.speed + amount > self.topSpeed):
            print("The speed you want to accelerate to exceeds the limit of the vehicle")
        else:
            self.speed += amount