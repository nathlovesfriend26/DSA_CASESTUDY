import random

from base_module import ProgramModule


class TowerOfHanoiSystem(ProgramModule):
    def __init__(self):
        super().__init__("Disk Stack Game (Tower of Hanoi)")
        self.disk_count = 7
        self.pegs = "ABC"
        self.stacks = [[None] * (self.disk_count + 1) for _ in range(3)]
        self.tops = [0, 0, 0]
        self.moves = 0

    def clear_stack(self, peg):
        self.tops[peg] = 0

    def empty_stack(self, peg):
        return self.tops[peg] == 0

    def full_stack(self, peg):
        return self.tops[peg] == self.disk_count

    def push(self, peg, disk):
        if self.full_stack(peg):
            raise OverflowError("Stack overflow: the peg is full")
        self.tops[peg] += 1
        self.stacks[peg][self.tops[peg]] = disk

    def pop(self, peg):
        if self.empty_stack(peg):
            raise IndexError("Stack underflow: the peg is empty")
        disk = self.stacks[peg][self.tops[peg]]
        self.tops[peg] -= 1
        return disk

    def setup(self):
        for peg in range(3):
            self.clear_stack(peg)
        disks = list(range(1, self.disk_count + 1))
        random.shuffle(disks)
        for disk in disks:
            self.push(0, disk)
        self.moves = 0

    def display_pegs(self):
        width = 2 * self.disk_count + 1
        print()
        for level in range(self.disk_count, 0, -1):
            row = ""
            for peg in range(3):
                if level <= self.tops[peg]:
                    disk = self.stacks[peg][level]
                    cell = f"{'=' * disk}{disk}{'=' * disk}"
                else:
                    cell = "|"
                row += "  " + cell.center(width)
            print(row)
        print("".join("  " + "-" * width for _ in range(3)))
        print("".join("  " + self.pegs[peg].center(width) for peg in range(3)))
        print(f"\n  Moves: {self.moves}")

    def group_of(self, peg, count):
        return self.stacks[peg][self.tops[peg] - count + 1 : self.tops[peg] + 1]

    def ask_peg(self, prompt, allow_quit=False):
        while True:
            text = input(prompt).strip().upper()
            if allow_quit and text == "Q":
                return None
            if len(text) == 1 and text in self.pegs:
                return self.pegs.index(text)
            if allow_quit:
                print("  Invalid input. Enter A, B or C (or Q to quit).")
            else:
                print("  Invalid input. Enter A, B or C.")

    def ask_group_size(self, limit):
        prompt = f"How many disks to move as a group? (1-{limit}): "
        while True:
            try:
                number = int(input(prompt).strip())
            except ValueError:
                number = 0
            if 1 <= number <= limit:
                return number
            print(f"  Invalid number. Enter a whole number from 1 to {limit}.")

    @staticmethod
    def ask_play_again():
        while True:
            answer = input("\nPlay again? (y/n): ").strip().lower()
            if answer in ("y", "n"):
                return answer == "y"
            print("  Please enter 'y' or 'n' only.")

    def move_group(self, source, destination):
        if source == destination:
            print("\n  Illegal move! The source and destination are the same peg.")
            return False
        if self.empty_stack(source):
            print(f"\n  Illegal move! Peg {self.pegs[source]} is empty. There is no disk to move.")
            return False

        limit = min(self.tops[source], self.disk_count - self.tops[destination])
        if limit == 0:
            print(f"\n  Illegal move! Peg {self.pegs[destination]} is full.")
            return False

        count = self.ask_group_size(limit)
        before = self.group_of(source, count)
        for _ in range(count):
            self.push(destination, self.pop(source))

        after = self.group_of(destination, count)
        self.moves += 1
        if count == 1:
            print(f"\n  Disk {after[0]} moved from peg {self.pegs[source]} to peg {self.pegs[destination]}.")
        else:
            print(f"\n  {count} disks moved from peg {self.pegs[source]} to peg {self.pegs[destination]}.")
            print(f"  Group before (bottom -> top): {' '.join(map(str, before))}")
            print(f"  Group after  (bottom -> top): {' '.join(map(str, after))}")
        return True

    def play(self):
        self.setup()
        print("\n  Start: peg A holds the disks in random order.")
        print("  Rules: move one or more disks at a time (the top disks only),")
        print("         and a group arrives in inverse order.")

        while True:
            self.display_pegs()
            source = self.ask_peg("\nMove from peg (A/B/C, or Q to quit): ", allow_quit=True)
            if source is None:
                print("\n  Game ended.")
                return
            destination = self.ask_peg("Move to peg (A/B/C): ")
            self.move_group(source, destination)

    def run(self):
        print("==================================")
        print("        DISK STACK GAME")
        print(f"        ({self.disk_count} disks | 3 stacks)")
        print("==================================")

        while True:
            self.play()
            if not self.ask_play_again():
                break

        print("\nThank you for playing!")


def main():
    try:
        TowerOfHanoiSystem().run()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram interrupted. Goodbye!")


if __name__ == "__main__":
    main()
