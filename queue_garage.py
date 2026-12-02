from collections import deque
from base_module import ProgramModule


class QueueGarageSystem(ProgramModule):
    MAX_CAPACITY = 10

    def __init__(self):
        super().__init__("Queue Garage Parking System (FIFO)")
        self._reset_state()

    def _reset_state(self):
        self.garage = deque()
        self.entered_totalamount = 0
        self.departed_totalamount = 0
        self.activity_tracker = []
        self.car_status = {}

    def enter_car(self, license_plate):
        plate = license_plate.strip().upper()

        if len(self.garage) >= self.MAX_CAPACITY:
            print(
                f"\n[NOTICE] The garage is full (max {self.MAX_CAPACITY} cars). "
                "No more cars can enter until a car departs."
            )
            return

        if plate in self.garage:
            print(f"\n[NOTICE] Car '{plate}' is already in the garage.")
            return

        self.garage.append(plate)
        self.entered_totalamount += 1

        if plate not in self.car_status:
            self.car_status[plate] = {"arrival": 0, "departure": 0}
        self.car_status[plate]["arrival"] += 1

        activity = f"Car '{plate}' ENTERED the garage."
        self.activity_tracker.append(activity)
        print(f"\n[ENTRY] {activity}")

    def depart_car(self, target_car):
        plate = target_car.strip().upper()

        if not self.garage:
            print("\n[NOTICE] The garage is empty. No cars to depart.")
            return

        if plate not in self.garage:
            print(f"\n[NOTICE] Car '{plate}' is not in the garage.")
            return

        moved_cars = []
        while self.garage[0] != plate:
            moved_car = self.garage.popleft()
            self.garage.append(moved_car)
            moved_cars.append(moved_car)

            self.car_status[moved_car]["departure"] += 1
            self.car_status[moved_car]["arrival"] += 1
            self.departed_totalamount += 1
            self.entered_totalamount += 1
            print(
                f"[NOTICE] Car '{moved_car}' moved out and went to the back "
                f"to allow '{plate}' to depart."
            )

        leaving = self.garage.popleft()
        self.departed_totalamount += 1
        self.car_status[leaving]["departure"] += 1

        activity = f"Car '{leaving}' DEPARTED the garage."
        self.activity_tracker.append(activity)

        if moved_cars:
            self.activity_tracker.append(
                f"Cars moved to allow '{leaving}' to depart: {moved_cars} "
                f"({len(moved_cars)} car(s) moved. Total cars in garage: {len(self.garage)})"
            )

        print(f"\n[DEPARTURE] {activity}")

    def display_status(self):
        print("\n" + "=" * 46)
        print("                GARAGE STATUS                 ")
        print("=" * 46)
        print(f"Current Cars in Garage (Front to Back): {list(self.garage)}")
        print(f"Total Cars Entered : {self.entered_totalamount}")
        print(f"Total Cars Departed: {self.departed_totalamount}")
        print(f"Cars Actively Parked Inside: {len(self.garage)} / {self.MAX_CAPACITY}")
        print("-" * 46)
        print("PER-CAR ARRIVAL & DEPARTURE COUNTS:")
        if not self.car_status:
            print("  No cars recorded yet.")
        else:
            for car, counts in self.car_status.items():
                status = "Parked" if car in self.garage else "Departed"
                print(
                    f"  - {car} ({status}): {counts['arrival']} Arrival(s) | "
                    f"{counts['departure']} Departure(s)"
                )

        print("-" * 46)
        print("ALL-TIME TRACKER ACTIVITY LOG:")
        if not self.activity_tracker:
            print("  No activity recorded yet.")
        else:
            for log in self.activity_tracker:
                print(f"  - {log}")
        print("=" * 46)

    def run(self) -> None:
        self._reset_state()
        while True:
            print("\nThe BOYS Garage Parking System (FIFO Queue)")
            print("1. Enter a Car")
            print("2. Depart a Car")
            print("3. Display Garage Status")
            print("4. Back to Main Menu")

            option = input("Select an option (1-4): ").strip()

            if option == "1":
                print("\n--- Enter a Car ---")
                print(f"Note: The garage can hold a maximum of {self.MAX_CAPACITY} cars.")
                plate_license = input("Enter car identifier / license plate: ").strip()
                if plate_license:
                    self.enter_car(plate_license)
                else:
                    print("[NOTICE] License plate cannot be empty.")

            elif option == "2":
                print("\n--- Depart a Car ---")
                if not self.garage:
                    print("[NOTICE] The garage is empty. No cars to depart.")
                else:
                    print(f"Current cars inside: {list(self.garage)}")
                    target_car = input("Enter license plate of the car to depart: ").strip()
                    if target_car:
                        self.depart_car(target_car)
                    else:
                        print("[NOTICE] License plate cannot be empty.")

            elif option == "3":
                self.display_status()

            elif option == "4":
                print("Returning to Main Menu...")
                break

            else:
                print("\n[NOTICE] Invalid option. Please select 1 to 4.")
