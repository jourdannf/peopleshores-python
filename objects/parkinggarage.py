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
            if spot.car_assigned is None:
                print(car_parking.license_res, "has been assigned to parking spot", spot.id, sep=" ")
                spot.car_assigned = car_parking
                return spot.id

        print("There are currently no parking spots available car", car_parking.license_res)


ps1 = ParkingSpot(1, None)
ps2 = ParkingSpot(2, None)
ps3 = ParkingSpot(3, None)
ps4 = ParkingSpot(4, None)

parking_spots_list = [ps1, ps2, ps3, ps4]

c1 = LuxuryCar(30, 100, 'DS87478', 80)
c2 = SportsCar(59, 150, 'HE48934', 100)
c3 = FamilyCar(20, 100, 'OE58754')
c4 = FamilyCar(50, 100, 'KD88979')
c5 = FamilyCar(20, 100, 'DG56845')

pg = ParkingGarage(parking_spots_list)

pg.park_car(c1)
pg.park_car(c5)
pg.park_car(c3)
pg.park_car(c2)
pg.park_car(c4)

