from car import *
from datetime import *
import math

class ParkingSpot(object):
    def __init__(self, id, car_assigned, paid_charge=False):
        self.id = id
        self.car_assigned = car_assigned
        self.paid_charge = paid_charge
        self.park_start = None

    def start_time(self):
        self.park_start = datetime.now()

class ParkingGarage(object):
    def __init__(self, parking_spots, charge_rate):
        self.parking_spots = parking_spots
        self.charge_rate = charge_rate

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
                spot.start_time()
                return spot.id

        print("There are currently no parking spots available car", car_parking.license_res)

    def unpark_car(self, spot_id):
        for spot in self.parking_spots:
            if spot_id == spot.id:
                if spot.paid_charge == True:
                    print(str(spot.car_assigned), "is being unparked from parking spot ", str(spot.id))
                    spot.start_time = None
                    spot.car_assigned = None
                    spot.paid_charge = False
                    return
                else:
                    print("You haven't paid the parking charge. Please pay the charge to leave the parking garage")
                    return
        print("This is not a valid parking spot you can unpark your car from.")

    def pay_fee(self, spot_id):
        
        
        for spot in self.parking_spots:
            if spot_id == spot.id:
                if spot.paid_charge == False:
                    if spot.car_assigned is not None:
                        hours = datetime.now() - spot.park_start
                        hours = math.ceil(hours.seconds/3600)

                        if (datetime.now().hour < 6 or datetime.now().hour > 20):
                            self.charge_rate = 0.5
                        else:
                            self.charge_rate = 2
                        
                        total_owed = self.charge_rate * hours
                        
                        print("Ok, your price for parking is " + str(total_owed))
                        
                        spot.paid_charge = True
                        return
                    else:
                        print("There is no car assigned to this parking spot")
                else:
                    print("This charge for this spot has already been paid")
                    return

        print("This is not a valid parking spot.")
            


# ps1 = ParkingSpot(1, None)
# ps2 = ParkingSpot(2, None)
# ps3 = ParkingSpot(3, None)
# ps4 = ParkingSpot(4, None)

# parking_spots_list = [ps1, ps2, ps3, ps4]

# c1 = LuxuryCar(30, 100, 'DS87478', 80)
# c2 = SportsCar(59, 150, 'HE48934', 100)
# c3 = FamilyCar(20, 100, 'OE58754')
# c4 = FamilyCar(50, 100, 'KD88979')
# c5 = FamilyCar(20, 100, 'DG56845')

# pg = ParkingGarage(parking_spots_list, 2)

# pg.park_car(c1)
# pg.park_car(c5)
# pg.park_car(c3)
# pg.park_car(c2)
# pg.park_car(c4)



    

