from parkinggarage import *
from car import *

ps1 = ParkingSpot(1, None)
ps2 = ParkingSpot(2, None)
ps3 = ParkingSpot(3, None)
ps4 = ParkingSpot(4, None)

parking_spots_list = [ps1, ps2, ps3, ps4]

CHARGE_RATE = 2
pg = ParkingGarage(parking_spots_list, CHARGE_RATE)

cars_available = []

while True:
    option = int(input("1. Create Car \n2. Park Car \n3. Pay for Parking \n4. Leave Parking Spot \n5. Exit\n"))

    if option == 1:
        car_type = int(input("Chooose which car you want create \n1. Family Car \n2. Luxury Car \n3. Sports Car \n4. Luxury Sports Car\n"))

        car_names = ["Family Car", "Luxury Car", "Sports Car"]
        car_chosen = car_names[car_type - 1]

        top_speed = int(input("What's the maximum speed of your " + car_chosen + ": "))
        license_res = input("What's the license of your " + car_chosen + ": ")

        if car_type == 1:
            #Need speed, top speed, license registration
            cars_available.append(FamilyCar(top_speed, license_res))
        elif car_type == 2:
            leather_quality = int(input("What's the leather quality of your " + car_chosen + " (Enter a number from 1-100): "))
            cars_available.append(LuxuryCar(top_speed, license_res, leather_quality))
        elif car_type == 3:
            cleanliness = int(input("What's the cleanliness of your " + car_chosen + " (Enter a number from 1-100): "))
            cars_available.append(SportsCar(top_speed, license_res, cleanliness))
        elif car_type == 4:
            leather_quality = int(input("What's the leather quality of your " + car_chosen + " (Enter a number from 1-100): "))
            cleanliness = int(input("What's the cleanliness of your " + car_chosen + " (Enter a number from 1-100): "))
            cars_available.append(LuxurySportsCar(top_speed, license_res, leather_quality, cleanliness))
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
        spot = int(input("Enter the ID of the parking spot you want to pay for: "))

        pg.pay_fee(spot)

        print("Thank you for paying. Have a great day")

    if option == 4:  
        for spot in pg.parking_spots:
            print("Parking Spot ", str(spot.id), " holds ", spot.car_assigned if spot.car_assigned is not None else "no car")

        parking_spot = int(input("Which parking spot did you want to unpark from: "))

        pg.unpark_car(parking_spot)
        
    if option == 5:
        break