
from typing import List
from car import Car


class Garage:
    def __init__(self):
        self.cars: List[Car] = []

    def add_car(self, car: Car):
        car.id = len(self.cars) + 1
        self.cars.append(car)
        return car

    def get_cars(self):
        return self.cars

    def get_car(self, car_id: int):
        for car in self.cars:
            if car.id == car_id:
                return car
        return None
