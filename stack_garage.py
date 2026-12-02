import re
from base_module import ProgramModule


class StackGarageSystem(ProgramModule):
    MAX = 10

    def __init__(self):
        super().__init__("Stack Garage Parking System (LIFO)")
        self._reset_state()

    def _reset_state(self):
        self.stack = [None] * (self.MAX + 1)
        self.top = 0
        self.arrivals = {}
        self.departures = {}
        self.total_arrivals = 0
        self.total_departures = 0

    def empty_stack(self):
        return self.top == 0

    def full_stack(self):
        return self.top == self.MAX

    def push(self, plate):
        if self.full_stack():
            raise OverflowError("Stack overflow: Oh no! garage is full")
        self.top += 1
        self.stack[self.top] = plate

    def pop(self):
        if self.empty_stack():
            raise IndexError("Stack underflow: Oh no! garage is empty")
        plate = self.stack[self.top]
        self.top -= 1
        return plate

    def record_arrival(self, plate):
        self.arrivals[plate] = self.arrivals.get(plate, 0) + 1
        self.departures.setdefault(plate, 0)
        self.total_arrivals += 1

    def record_departure(self, plate):
        self.departures[plate] = self.departures.get(plate, 0) + 1
        self.total_departures += 1

    def is_parked(self, plate):
        return any(self.stack[i] == plate for i in range(1, self.top + 1))

    def slot_of(self, plate):
        for i in range(1, self.top + 1):
            if self.stack[i] == plate:
                return i
        return 0

    def display_garage(self):
        print("\n  ||| GARAGE (TOP -> BOTTOM) |||")
        if self.empty_stack():
            print("  [ garage is empty ]")
        else:
            for i in range(self.top, 0, -1):
                marker = "   <-- TOP" if i == self.top else ""
                print(f"  {i:2d} | {self.stack[i]}{marker}")
        print(f"  Cars in garage: {self.top} / {self.MAX}")
        print(f"  Available slots: {self.MAX - self.top}")
        print(" +-----------------------------+")

    def display_records(self):
        print("\n  ||| COUNTERS PER PLATE NUMBER |||")
        if not self.arrivals:
            print("  [ no cars recorded yet ]")
        else:
            print("  No  Plate      Arrivals  Departures  Status")
            print("  ----------------------------------------------")
            for n, plate in enumerate(self.arrivals, 1):
                slot = self.slot_of(plate)
                status = f"Inside (slot {slot})" if slot else "Outside"
                print(
                    f"  {n:<3} {plate:<10} {self.arrivals[plate]:<9} {self.departures[plate]:<11} {status}"
                )
            print("  ----------------------------------------------")
        print(f"  TOTAL ARRIVALS  : {self.total_arrivals}")
        print(f"  TOTAL DEPARTURES: {self.total_departures}")

    def _ask_action(self):
        while True:
            choice = (
                input(
                    "Arrival, Departure, Status, or Back? ('a' = arrival, 'd' = departure, 's' = status, 'q' = menu): "
                )
                .strip()
                .lower()
            )
            if choice in ("a", "d", "s", "q"):
                return choice
            print("  Invalid choice. Please enter 'a', 'd', 's', or 'q' only.\n")

    def _ask_count(self, action):
        if action == "a":
            limit = self.MAX - self.top
            if limit == 0:
                print("\n  Garage is FULL. No car can arrive.")
                return 0
            prompt = f"How many cars will arrive? (1-{limit} available slot(s)): "
        else:
            limit = self.top
            if limit == 0:
                print("\n  Garage is empty. No car to depart.")
                return 0
            prompt = f"How many cars will depart? (1-{limit} car(s) in the garage): "

        while True:
            try:
                number = int(input(prompt).strip())
            except ValueError:
                number = 0
            if 1 <= number <= limit:
                return number
            print(f"  Invalid number. Enter a whole number from 1 to {limit}.")

    def _ask_plate(self, label=""):
        while True:
            plate = input(f"\nEnter plate number{label}: ").strip().upper()
            cleaned = plate.replace(" ", "").replace("-", "")
            if re.fullmatch(r"[A-Z0-9]{5,8}", cleaned):
                return cleaned
            print("  Invalid plate. Use 5-8 letters/numbers only (e.g., ABC123).")

    def arrive(self, plate):
        if self.is_parked(plate):
            print(f"\n  Car {plate} is already inside the garage.")
            return False
        if self.full_stack():
            print(f"\n  Garage is FULL. Car {plate} cannot enter.")
            return False

        self.push(plate)
        self.record_arrival(plate)
        print(f"\n  Car {plate} has parked in slot {self.top}.")
        print(
            f"  Car {plate} -> arrived {self.arrivals[plate]} time(s), "
            f"departed {self.departures[plate]} time(s)."
        )
        return True

    def depart(self, plate):
        if not self.is_parked(plate):
            print(f"\n  Car {plate} is not in the garage.")
            return False

        temp = []
        while self.stack[self.top] != plate:
            item = self.pop()
            self.record_departure(item)
            temp.append(item)
            print(f"\n  Car {item} is moved out temporarily to make way.")
            print(
                f"  Car {item} -> arrived {self.arrivals[item]} time(s), "
                f"departed {self.departures[item]} time(s)."
            )

        self.pop()
        self.record_departure(plate)
        print(f"\n  Car {plate} has left the garage.")
        print(
            f"  Car {plate} -> arrived {self.arrivals[plate]} time(s), "
            f"departed {self.departures[plate]} time(s)."
        )

        while temp:
            item = temp.pop()
            self.push(item)
            self.record_arrival(item)
            print(f"\n  Car {item} comes back to slot {self.top}.")
            print(
                f"  Car {item} -> arrived {self.arrivals[item]} time(s), "
                f"departed {self.departures[item]} time(s)."
            )
        return True

    def _process_cars(self, action):
        total = self._ask_count(action)
        if total == 0:
            return

        done = 0
        while done < total:
            label = f" for car {done + 1} of {total}" if total > 1 else ""
            plate = self._ask_plate(label)
            success = self.arrive(plate) if action == "a" else self.depart(plate)
            if success:
                done += 1

        word = "arrived" if action == "a" else "departed"
        print(f"\n  Total: {total} car(s) {word}.")

    def run(self) -> None:
        self._reset_state()
        print("\n+--------------------------------+")
        print("       PUP PARKING GARAGE")
        print(f"   (Capacity: {self.MAX} cars | LIFO)")
        print("+--------------------------------+")

        while True:
            action = self._ask_action()
            if action == "q":
                print("\nReturning to Main Menu...")
                break
            if action == "s":
                self.display_garage()
                self.display_records()
                print()
                continue

            self._process_cars(action)
            self.display_garage()
