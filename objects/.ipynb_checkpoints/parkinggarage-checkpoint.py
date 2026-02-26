from car import *

class ParkingSpot(object):
    def __init__(self, id, car_assigned):
        self.id = id
        self.car_assigned = car_assigned

class ParkingGarage(object):
    def __init__(self, parking_spots):
        self.parking_spots = parking_spots

    def add_parking_spot(self, parking_spot):
        self.parking_spots.append(parking_spot)

    def remove_parking_spot(self, parking_spot):
        self.parking_spots.remove(parking_spot)

    def park_car(self, car_parking):
        for spot in self.parking_spots:
            if spot.car_assigned == car_parking:
                print("This car is already in a parking spot")
                return
            
            if spot.car_assigned is None:
                print(car_parking.license_res, "has been assigned to parking spot", spot.id, sep=" ")
                spot.car_assigned = car_parking
                return spot.id

        print("There are currently no parking spots available car", car_parking.license_res)

    def unpark_car(self, car_unparking):
        for spot in self.parking_spots:
            if spot.car_assigned == car_unparking:
                spot.car_assigned = None
                print(car_unparking.license_res + " has been unparked from " + str(spot.id))
                return
        print(car_unparking.license_res + " never parked in our parking lot.")


ps1 = ParkingSpot(1, None)
ps2 = ParkingSpot(2, None)
ps3 = ParkingSpot(3, None)
ps4 = ParkingSpot(4, None)

parking_spots_list = [ps1, ps2, ps3, ps4]

# c1 = LuxuryCar(30, 100, 'DS87478', 80)
# c2 = SportsCar(59, 150, 'HE48934', 100)
# c3 = FamilyCar(20, 100, 'OE58754')
# c4 = FamilyCar(50, 100, 'KD88979')
# c5 = FamilyCar(20, 100, 'DG56845')

pg = ParkingGarage(parking_spots_list)

# pg.park_car(c1)
# pg.park_car(c5)
# pg.park_car(c3)
# pg.park_car(c2)
# pg.park_car(c4)

cars_available = []

while True:
    option = int(input("""
    1. Create Car
    2. Park Car
    3. Leave Parking Spot
    4. Exit
    """))

    if option == 1:
        car_type = int(input("""
        Chooose which car you want create:
        1. Family Car
        2. Luxury Car
        3. Sports Car
        4. Luxury Sports Car
        """))

        car_names = ["Family Car", "Luxury Car", "Sports Car"]
        car_chosen = car_names[car_type - 1]

        speed = int(input("What's the speed of your " + car_chosen + ": "))
        top_speed = int(input("What's the maximum speed of your " + car_chosen + ": "))
        license_res = input("What's the license of your " + car_chosen + ": ")

        if car_type == 1:
            #Need speed, top speed, license registration
            cars_available.append(FamilyCar(speed, top_speed, license_res))
        elif car_type == 2:
            leather_quality = int(input("What's the leather quality of your " + car_chosen + " (Enter a number from 1-100): "))
            cars_available.append(LuxuryCar(speed, top_speed, license_res, leather_quality))
        elif car_type == 3:
            cleanliness = int(input("What's the cleanliness of your " + car_chosen + " (Enter a number from 1-100): "))
            cars_available.append(SportsCar(speed, top_speed, license_res, cleanliness))
        elif car_type == 4:
            leather_quality = int(input("What's the leather quality of your " + car_chosen + " (Enter a number from 1-100): "))
            cleanliness = int(input("What's the cleanliness of your " + car_chosen + " (Enter a number from 1-100): "))
            cars_available.append(LuxurySportsCar(speed, top_speed, license_res, leather_quality, cleanliness))
        else:
            print("That's not a car type that's available")

    if option == 2:
        if len(cars_available) == 0:
            print("There are no cars available to park")
            continue;
        
        print ("Cars Available to Park:")

        for i in range(len(cars_available)):
            print(i + 1, cars_available[i], sep=". ")
        
        car_pos = int(input("Which car would you like to park?" ))

        pg.park_car(cars_available[car_pos - 1])

    if option == 3:
        if len(cars_available) == 0:
            print("There are no cars available to unpark")
            continue;
        
        print ("Cars Available to Unpark:")

        for i in range(len(cars_available)):
            print(i + 1, cars_available[i], sep=". ")

        car_pos = int(input("Which car would you like to park?" ))

        pg.unpark_car(cars_available[car_pos - 1])
        
    if option == 4:
        break


