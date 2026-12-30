class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.is_running = False

    def start(self):
        if not self.is_running:
            self.is_running = True
            print(f"{self.brand} {self.model} started")
        else:
            print("Car is already running")

    def stop(self):
        if self.is_running:
            self.is_running = False
            print(f"{self.brand} {self.model} stopped")
        else:
            print("Car is already stopped")

    def info(self):
        print(f"{self.year} {self.brand} {self.model}")

# Example
my_car = Car("Toyota", "Fortuner", 2022)
my_car.info()
my_car.start()
my_car.stop()