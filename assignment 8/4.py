import random


class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, change_in_speed):
        self.current_speed += change_in_speed
        if self.current_speed > self.maximum_speed:
            self.current_speed = self.maximum_speed
        elif self.current_speed < 0:
            self.current_speed = 0

    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours


class Race:
    def __init__(self, name, distance_km, cars):
        self.name = name
        self.distance_km = distance_km
        self.cars = cars

    def hour_passes(self):
        for car in self.cars:
            car.accelerate(random.randint(-10, 15))
            car.drive(1)

    def print_status(self):
        print(f"\n{self.name} - {self.distance_km} km")
        print(f"{'Registration':<14}{'Max speed':>11}{'Speed':>9}{'Distance':>12}")
        print("-" * 46)
        for car in self.cars:
            print(f"{car.registration_number:<14}"
                  f"{car.maximum_speed:>8} km/h"
                  f"{car.current_speed:>6} km/h"
                  f"{car.travelled_distance:>9} km")

    def race_finished(self):
        return any(car.travelled_distance >= self.distance_km for car in self.cars)



cars = [Car(f"ABC-{i}", random.randint(100, 200)) for i in range(1, 11)]
race = Race("Grand Demolition Derby", 8000, cars)

hours = 0
while not race.race_finished():
    race.hour_passes()
    hours += 1
    if hours % 10 == 0:
        print(f"\nAfter {hours} hours:", end="")
        race.print_status()

if hours % 10 != 0:
    print(f"\nRace finished after {hours} hours:", end="")
    race.print_status()