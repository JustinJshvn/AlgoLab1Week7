class Appliance:
    def __init__(self, brand):
        self.brand = brand

    def turn_on(self):
        print(f"The {self.brand} appliance is now on.")

    def turn_off(self):
        print(f"The {self.brand} appliance is now off.")


class WashingMachine(Appliance):
    def __init__(self, brand, load_capacity):
        super().__init__(brand)
        self.load_capacity = load_capacity

    def turn_on(self):
        print(f"{self.brand} Washing Machine (capacity: {self.load_capacity}kg) is filling water and starting wash cycle.")


class Microwave(Appliance):
    def __init__(self, brand, power_level):
        super().__init__(brand)
        self.power_level = power_level

    def turn_on(self):
        print(f"{self.brand} Microwave is heating food at power level {self.power_level}.")


class Refrigerator(Appliance):
    def __init__(self, brand, temperature):
        super().__init__(brand)
        self.temperature = temperature

    def turn_on(self):
        print(f"{self.brand} Refrigerator is cooling at {self.temperature}°C.")


print("=== Appliance Control System ===")
appliances = []

while True:
    print("\nOptions:")
    print("1. Add Washing Machine")
    print("2. Add Microwave")
    print("3. Add Refrigerator")
    print("4. Turn ON all appliances")
    print("5. Turn OFF all appliances")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        brand = input("Enter brand name: ")
        load = input("Enter load capacity (kg): ")
        wm = WashingMachine(brand, load)
        appliances.append(wm)
        print(f"{brand} Washing Machine added.")
    elif choice == "2":
        brand = input("Enter brand name: ")
        try:
            power = int(input("Enter power level (1–10): "))
            micro = Microwave(brand, power)
            appliances.append(micro)
            print(f"{brand} Microwave added.")
        except ValueError:
            print("Error: Power level must be a number.")
    elif choice == "3":
        brand = input("Enter brand name: ")
        try:
            temp = float(input("Enter cooling temperature (°C): "))
            fridge = Refrigerator(brand, temp)
            appliances.append(fridge)
            print(f"{brand} Refrigerator added.")
        except ValueError:
            print("Error: Temperature must be a number.")
    elif choice == "4":
        if not appliances:
            print("No appliances available.")
        else:
            print("\nTurning ON all appliances:")
            for a in appliances:
                a.turn_on()
    elif choice == "5":
        if not appliances:
            print("No appliances available.")
        else:
            print("\nTurning OFF all appliances:")
            for a in appliances:
                a.turn_off()
    elif choice == "6":
        print("Exiting system. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")