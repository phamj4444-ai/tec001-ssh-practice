class laptop:
    def __init__(self, brand, ram):
        self.brand= brand
        self.ram=ram
        self.is_on = False
    def power_button(self):
        if not self.is_on:
            self.is_on=True
            print(f"the{self.brand}is now starting")
        else:
            print("shutting down")
if __name__=="__main__":
    my_laptop= laptop("macbook","67")
    my_laptop.power_button()
    print(dir(my_laptop))



    