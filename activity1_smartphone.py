class Smartphone:
    def __init__(self, brand, model, storage, battery_life):
        self._brand = brand
        self._model = model
        self._storage = storage  
        self._battery_life = battery_life  

    def show_info(self):
        print(f"Brand: {self._brand}, Model: {self._model}, Storage: {self._storage}GB, Battery Life: {self._battery_life}h")

    def charge(self, hours):
        self._battery_life += hours
        print(f"{self._model} charged for {hours} hours. Battery life now: {self._battery_life}h")

class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, battery_life, cooling_system):
        super().__init__(brand, model, storage, battery_life)
        self._cooling_system = cooling_system  

    def show_info(self):
        super().show_info()
        print(f"Cooling System: {self._cooling_system}")

phone1 = Smartphone("Apple", "iPhone 14", 128, 20)
phone2 = GamingSmartphone("Asus", "ROG Phone 6", 512, 15, "Advanced Liquid Cooling")

phone1.show_info()
phone2.show_info()
phone2.charge(5)
