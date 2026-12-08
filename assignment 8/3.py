class Elevator:
    def __init__(self, bottom_floor, top_floor, number=0):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.number = number
        self.current_floor = bottom_floor

    def floor_up(self):
        if self.current_floor < self.top_floor:
            self.current_floor += 1
            print(f"Elevator {self.number} is now at floor {self.current_floor}")

    def floor_down(self):
        if self.current_floor > self.bottom_floor:
            self.current_floor -= 1
            print(f"Elevator {self.number} is now at floor {self.current_floor}")

    def go_to_floor(self, target_floor):
        if not self.bottom_floor <= target_floor <= self.top_floor:
            print(f"Floor {target_floor} does not exist "
                  f"(floors {self.bottom_floor}-{self.top_floor})")
            return
        while self.current_floor < target_floor:
            self.floor_up()
        while self.current_floor > target_floor:
            self.floor_down()


class Building:
    def __init__(self, bottom_floor, top_floor, elevator_count):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.elevators = [
            Elevator(bottom_floor, top_floor, number)
            for number in range(elevator_count)
        ]

    def run_elevator(self, elevator_number, destination_floor):
        if not 0 <= elevator_number < len(self.elevators):
            print(f"There is no elevator number {elevator_number}")
            return
        self.elevators[elevator_number].go_to_floor(destination_floor)

    def fire_alarm(self):
        print("FIRE ALARM! Moving all elevators to the bottom floor.")
        for elevator in self.elevators:
            elevator.go_to_floor(self.bottom_floor)



building = Building(0, 8, 3)
building.run_elevator(0, 4)
building.run_elevator(1, 6)
building.run_elevator(2, 2)
building.fire_alarm()