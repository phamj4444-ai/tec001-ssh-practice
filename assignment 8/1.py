class Elevator:
    def __init__(self, bottom_floor, top_floor):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.current_floor = bottom_floor  # thang máy mới luôn ở tầng thấp nhất

    def floor_up(self):
        if self.current_floor < self.top_floor:
            self.current_floor += 1
            print(f"Elevator is now at floor {self.current_floor}")

    def floor_down(self):
        if self.current_floor > self.bottom_floor:
            self.current_floor -= 1
            print(f"Elevator is now at floor {self.current_floor}")

    def go_to_floor(self, target_floor):
        if not self.bottom_floor <= target_floor <= self.top_floor:
            print(f"Floor {target_floor} does not exist "
                  f"(floors {self.bottom_floor}-{self.top_floor})")
            return
        while self.current_floor < target_floor:
            self.floor_up()
        while self.current_floor > target_floor:
            self.floor_down()



h = Elevator(0, 10)
h.go_to_floor(5)
h.go_to_floor(h.bottom_floor)