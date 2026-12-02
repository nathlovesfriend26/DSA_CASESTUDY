from binary_tree import BinaryExpressionTreeSystem
from bst_tree import BSTVisualizerSystem
from queue_garage import QueueGarageSystem
from stack_garage import StackGarageSystem
from towerof_hanoi import TowerOfHanoiSystem


class DSAApplication:
    def __init__(self):
        self.modules = [
            QueueGarageSystem(),
            StackGarageSystem(),
            TowerOfHanoiSystem(),
            BSTVisualizerSystem(),
            BinaryExpressionTreeSystem(),
        ]

    def run(self):
        while True:
            print("\n======================================")
            print("       DATA STRUCTURES PROGRAMS")
            print("======================================")
            for number, module in enumerate(self.modules, start=1):
                print(f"{number}. {module.name}")
            print("0. Exit")

            choice = input("Select a program: ").strip()
            if choice == "0":
                print("Goodbye!")
                return

            if not choice.isdigit() or not 1 <= int(choice) <= len(self.modules):
                print(f"Invalid option. Enter a number from 0 to {len(self.modules)}.")
                continue

            self.modules[int(choice) - 1].run()


def main():
    DSAApplication().run()


if __name__ == "__main__":
    main()
