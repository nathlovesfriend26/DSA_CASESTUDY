import os
from base_module import ProgramModule


class Node:
    """Represents a single node in the Binary Search Tree."""
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key


class BinarySearchTree:
    """Represents the Binary Search Tree with a top-down diagram and duplicate nodes."""
    def __init__(self):
        self.root = None

    def insert(self, key):
        """Inserts a number into the BST (1st number becomes the root at the top)."""
        if self.root is None:
            self.root = Node(key)
        else:
            self._insert_recursive(self.root, key)

    def _insert_recursive(self, current_node, key):
        if key < current_node.val:
            if current_node.left is None:
                current_node.left = Node(key)
            else:
                self._insert_recursive(current_node.left, key)
        else:
            # Duplicate numbers (key >= current_node.val) go to the right subtree as separate nodes
            if current_node.right is None:
                current_node.right = Node(key)
            else:
                self._insert_recursive(current_node.right, key)

    def search(self, key):
        """Searches for a number in the BST and returns how many matching nodes exist."""
        return self._search_recursive(self.root, key)

    def _search_recursive(self, current_node, key):
        if current_node is None:
            return 0
        if key < current_node.val:
            return self._search_recursive(current_node.left, key)
        elif key > current_node.val:
            return self._search_recursive(current_node.right, key)
        else:
            return 1 + self._search_recursive(current_node.right, key)

    def inorder(self):
        """Returns nodes in In-order / Infix traversal (Left -> Root -> Right)."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.val)
            self._inorder_recursive(node.right, result)

    def display_tree(self):
        """Prints a top-down ASCII tree with the 1st number as the root at the top."""
        print("\n┌─────────────────────────────────────────────────┐")
        print("│     BINARY SEARCH TREE DIAGRAM (TOP-DOWN)       │")
        print("└─────────────────────────────────────────────────┘")
        if not self.root:
            print("  (Tree is empty)")
        else:
            lines, *_ = self._display_aux(self.root)
            for line in lines:
                print("  " + line)
        print("───────────────────────────────────────────────────")

    def _display_aux(self, node):
        """Returns list of strings, width, height, and horizontal root coordinate."""
        if node.right is None and node.left is None:
            line = str(node.val)
            width = len(line)
            return [line], width, 1, width // 2

        if node.right is None:
            lines, n, p, x = self._display_aux(node.left)
            s = str(node.val)
            u = len(s)
            first_line = (x + 1) * ' ' + (n - x - 1) * '_' + s
            second_line = x * ' ' + '/' + (n - x - 1 + u) * ' '
            shifted_lines = [line + u * ' ' for line in lines]
            return [first_line, second_line] + shifted_lines, n + u, p + 2, n + u // 2

        if node.left is None:
            lines, n, p, x = self._display_aux(node.right)
            s = str(node.val)
            u = len(s)
            first_line = s + x * '_' + (n - x) * ' '
            second_line = (u + x) * ' ' + '\\' + (n - x - 1) * ' '
            shifted_lines = [u * ' ' + line for line in lines]
            return [first_line, second_line] + shifted_lines, n + u, p + 2, u // 2

        left, n, p, x = self._display_aux(node.left)
        right, m, q, y = self._display_aux(node.right)
        s = str(node.val)
        u = len(s)
        first_line = (x + 1) * ' ' + (n - x - 1) * '_' + s + y * '_' + (m - y) * ' '
        second_line = x * ' ' + '/' + (n - x - 1 + u + y) * ' ' + '\\' + (m - y - 1) * ' '
        if p < q:
            left += [n * ' '] * (q - p)
        elif q < p:
            right += [m * ' '] * (p - q)
        lines = [first_line, second_line] + [a + u * ' ' + b for a, b in zip(left, right)]
        return lines, n + m + u, max(p, q) + 2, n + u // 2


def clear_screen():
    """Clears the terminal screen for a cleaner interactive experience."""
    os.system('cls' if os.name == 'nt' else 'clear')


def show_exit_panel():
    """Displays a confirmation panel before exiting the program."""
    while True:
        print("\n╔═════════════════════════════════════════╗")
        print("║              EXIT CONFIRMATION          ║")
        print("╠═════════════════════════════════════════╣")
        print("║  Are you sure you want to exit?         ║")
        print("║  All unsaved tree data will be lost.    ║")
        print("╚═════════════════════════════════════════╝")
        confirm = input("  Confirm exit [Y/N]: ").strip().upper()

        if confirm in ('Y', 'YES'):
            print("\n╔═════════════════════════════════════════╗")
            print("║   Thank you for using BST Visualizer!   ║")
            print("║                Goodbye!                 ║")
            print("╚═════════════════════════════════════════╝\n")
            return True
        elif confirm in ('N', 'NO'):
            print("\n  [✓] Returning to main menu...")
            return False
        else:
            print("  [!] Invalid input. Please enter 'Y' or 'N'.")


def pause():
    """Pauses execution so the user can read the output before returning to menu."""
    input("\nPress [Enter] to return to the menu...")


# ==========================================
# Execution
# ==========================================
class BSTVisualizerSystem(ProgramModule):
    def __init__(self):
        super().__init__("Binary Search Tree (BST)")

    def run(self):
        bst = BinarySearchTree()
        clear_screen()

        print("╔═══════════════════════════════════════════════════════╗")
        print("║         CASE STUDY 4: BINARY SEARCH TREE (BST)        ║")
        print("╚═══════════════════════════════════════════════════════╝")
        print("Enter at least 10 whole numbers separated by spaces.")
        print("The 1st number you enter will be the ROOT at the top!")
        print("Example: 50 30 70 20 40 60 80 50 30 65\n")

        # 1. Enforce minimum of 10 numbers (duplicates allowed)
        while True:
            raw_input = input("Enter numbers: ").strip()
            try:
                numbers = [int(item) for item in raw_input.split()]

                if len(numbers) < 10:
                    print(f"[!] You entered {len(numbers)} number(s). Please enter at least 10.\n")
                else:
                    break
            except ValueError:
                print("[!] Invalid input. Please enter whole numbers separated by spaces.\n")

        for num in numbers:
            bst.insert(num)

        print(f"\n[✓] BST created successfully! Root node at the top: {numbers[0]}")
        bst.display_tree()
        pause()

        # 2. Interactive Loop
        while True:
            clear_screen()
            print("╔═════════════════════════════════════════╗")
            print("║          BST INTERACTIVE MENU           ║")
            print("╠═════════════════════════════════════════╣")
            print("║  [1] Display Tree Illustration          ║")
            print("║  [2] Insert a New Number                ║")
            print("║  [3] Search for a Number                ║")
            print("║  [4] Show In-order (Infix) Traversal    ║")
            print("║  [5] Exit Program                       ║")
            print("╚═════════════════════════════════════════╝")

            choice = input("\nSelect an option (1-5): ").strip()

            if choice == '1':
                bst.display_tree()
                pause()

            elif choice == '2':
                try:
                    val = int(input("\nEnter number to insert: "))
                    bst.insert(val)
                    print(f"\n[✓] Inserted {val} into the tree.")
                    bst.display_tree()
                except ValueError:
                    print("\n[!] Please enter a valid integer.")
                pause()

            elif choice == '3':
                try:
                    val = int(input("\nEnter number to search: "))
                    occurrences = bst.search(val)
                    if occurrences > 0:
                        print(f"\n[✓] Result: {val} WAS FOUND in the tree (Node count: {occurrences}).")
                    else:
                        print(f"\n[✗] Result: {val} was NOT found in the tree.")
                except ValueError:
                    print("\n[!] Please enter a valid integer.")
                pause()

            elif choice == '4':
                print("\n┌─────────────────────────────────────────┐")
                print("│       IN-ORDER (INFIX) TRAVERSAL        │")
                print("└─────────────────────────────────────────┘")
                print(f"  Left -> Root -> Right:\n  {bst.inorder()}")
                pause()

            elif choice == '5':
                if show_exit_panel():
                    break

            else:
                print("\n[!] Invalid choice. Please select a number from 1 to 5.")
                pause()


def main():
    BSTVisualizerSystem().run()


if __name__ == "__main__":
    main()
