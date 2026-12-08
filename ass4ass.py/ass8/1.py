class Elevator:
    def __init__(self, bottom_floor, top_floor):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.floor = bottom_floor 
    

    def floor_up(self):
        """move one floor up and report the current floor."""
        if self.floor < self.top_floor:
            self.floor += 1
        print(f"Elevator is at floor {self.floor}")

    def floor_down(self):
        """ mone floor down and report the current floor."""
        if self.floor > self.bottom_floor:
            self.floor -= 1
        print(f"Elevator is at floor {self.floor}")
    def go_to_floor(self, target):
        """floor up / floor down """
        if not self.bottom_floor <= target <= self.top_floor:
            print(f"Floor {target} does not exist "
                  f"({self.bottom_floor}-{self.top_floor}).")
            return
        while self.floor < target:
            self.floor_up()
        while self.floor > target:
            self.floor_down()
if __name__ == "__main__":
    h = Elevator(1, 10)
    h.go_to_floor(5)             
    h.go_to_floor(h.bottom_floor)



