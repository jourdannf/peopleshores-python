from abc import ABCMeta, abstractmethod

class Car(metaclass=ABCMeta):
    def __init__(self, speed, top_speed, license_res):
        self.speed = speed
        self.topSpeed = top_speed
        self.license_res = license_res

    def __str__(self):
        return 'Car[' + self.license_res + ']'

    def accelerate(self, amount):
        if (self.speed + amount > self.topSpeed):
            print("The speed you want to accelerate to exceeds the limit of the vehicle")
        else:
            self.speed += amount

    @abstractmethod
    def oil_up_car(self):
        pass

    def clean_car(self):
        print("Cleaning the car with nothing special.")
        print ("It will cost $100")

class FamilyCar(Car):

    # def __str__(self):
    #     return super().__str__()
                   
    def oil_up_car(self):
        print("""Family car is being tuned up... 
        We will use an inexpensive oil to save money!
        Cost is incoming...""")

        print("The cost is $50")
    

class LuxuryCar(Car):
    def __init__(self, speed, topSpeed, licesnse_res, leather_quality):
        super().__init__(speed, topSpeed, licesnse_res)
        self.leather_quality = leather_quality

    def oil_up_car(self):
        print("""Luxury car is being tuned up... 
        We will use an good oil to make sur your car runs nicely!
        Cost is incoming...""")

        print("The cost is $100")

    def clean_car(self):
        if (self.leather_quality <= 50):
            print("Cleaning the car with practical seats. It will cost $100")
        elif (self.leather_quality <= 75):
            print("Cleaning the car with durable and breathable seats. It will cost $125")
        else:
            print("Cleaning the car with unique seats. It will cost $175")

    def play_entertainment_system(self, movie_title):
        print("Playing", movie_title, "in the car", sep=" ")

class SportsCar(Car):
    def __init__(self, speed, topSpeed, licesnse_res, cleanliness):
        super().__init__(speed, topSpeed, licesnse_res)
        self.cleanliness = cleanliness

    def oil_up_car(self):
        print("""Luxury car is being tuned up... 
        We will use an expensive oil to make sur your car runs nicely!
        Cost is incoming...""")

        print("The cost is $100")

    def clean_car(self):
        if self.cleanliness >= 100:
            print("Car is already clean. Take your car for a spin before bringing it in for a clean")
        else:
            super().clean_car()

class LuxurySportsCar(SportsCar, LuxuryCar):
    def __init__(self, speed, topSpeed, licesnce_res, leather_quality, cleanliness):
        LuxuryCar.__init__(self, speed, topSpeed, licesnce_res, leather_quality);
        self.cleanliness = cleanliness
    
