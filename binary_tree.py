import re
from base_module import ProgramModule



class ExprNode:
    def __init__(self, value, is_operator=False):
        self.value = value
        self.is_operator = is_operator
        self.left = None
        self.right = None

    def display_label(self):
        """Wraps operators in brackets so they stand out visually from operands."""
        return f"[{self.value}]" if self.is_operator else str(self.value)
    

class BinaryExpressionTreeSystem(ProgramModule):
    def __init__(self):
        super().__init__("Binary Tree (Expression Tree & Traversals)")

    @staticmethod
    def get_precedence(op):
        if op == "^":
            return 3
        if op in ("*", "/"):
            return 2
        if op in ("+", "-"):
            return 1
        return 0

    @staticmethod
    def is_right_associative(op):
        return op == "^"

    def tokenize_expression(self, expr):
        # Match decimals first (\d+\.\d+), then integers (\d+), single letters, or symbols
        raw_tokens = re.findall(r"\d+\.\d+|\d+|[a-zA-Z]|\S", expr)
        tokens = []

        for i, token in enumerate(raw_tokens):
            # Support unary minus (e.g., "-5" at start, after "(", or after an operator)
            if token == "-" and (i == 0 or raw_tokens[i - 1] in {"(", "+", "-", "*", "/", "^"}):
                tokens.append("0")
            tokens.append(token)

            # Support implicit multiplication (e.g., "2A", "(A+B)(C+D)", "3(X+1)")
            if i + 1 < len(raw_tokens):
                curr = token
                nxt = raw_tokens[i + 1]
                curr_is_operand = curr.replace(".", "", 1).isalnum() or curr == ")"
                nxt_is_operand = nxt.replace(".", "", 1).isalnum() or nxt == "("
                if curr_is_operand and nxt_is_operand:
                    tokens.append("*")
        return tokens

    def parse_expression(self, expr):
        tokens = self.tokenize_expression(expr)
        output = []
        operators = []
        valid_ops = {"+", "-", "*", "/", "^"}

        for token in tokens:
            if token.replace(".", "", 1).isalnum():
                output.append(token)
            elif token in valid_ops:
                while (
                    operators
                    and operators[-1] != "("
                    and (
                        self.get_precedence(operators[-1]) > self.get_precedence(token)
                        or (
                            self.get_precedence(operators[-1]) == self.get_precedence(token)
                            and not self.is_right_associative(token)
                        )
                    )
                ):
                    output.append(operators.pop())
                operators.append(token)
            elif token == "(":
                operators.append(token)
            elif token == ")":
                while operators and operators[-1] != "(":
                    output.append(operators.pop())
                if not operators or operators[-1] != "(":
                    raise ValueError("Mismatched closing parenthesis ')'.")
                operators.pop()
            else:
                raise ValueError(f"Unsupported character: '{token}'")

        while operators:
            op = operators.pop()
            if op == "(":
                raise ValueError("Mismatched opening parenthesis '('.")
            output.append(op)

        stack = []
        for token in output:
            is_op = token in valid_ops
            node = ExprNode(token, is_operator=is_op)
            if is_op:
                if len(stack) < 2:
                    raise ValueError(f"Missing operand for operator '{token}'.")
                node.right = stack.pop()
                node.left = stack.pop()
            stack.append(node)

        if len(stack) != 1:
            raise ValueError("Invalid or incomplete expression.")
        return stack[0]

    def evaluate_tree(self, node):
        """Evaluates the expression tree if it contains only numbers (returns None if variables exist)."""
        if node is None:
            return None
        if not node.is_operator:
            try:
                return float(node.value)
            except ValueError:
                return None

        left_val = self.evaluate_tree(node.left)
        right_val = self.evaluate_tree(node.right)
        if left_val is None or right_val is None:
            return None

        if node.value == "+":
            return left_val + right_val
        if node.value == "-":
            return left_val - right_val
        if node.value == "*":
            return left_val * right_val
        if node.value == "/":
            if right_val == 0:
                raise ZeroDivisionError("Division by zero.")
            return left_val / right_val
        if node.value == "^":
            return left_val ** right_val
        return None

    def traverse_tlr(self, node, result=None):
        if result is None:
            result = []
        if node:
            result.append(str(node.value))
            self.traverse_tlr(node.left, result)
            self.traverse_tlr(node.right, result)
        return result

    def traverse_ltr(self, node, result=None):
        if result is None:
            result = []
        if node:
            self.traverse_ltr(node.left, result)
            result.append(str(node.value))
            self.traverse_ltr(node.right, result)
        return result

    def traverse_ltr_grouped(self, node):
        """Returns fully parenthesized In-order expression to preserve exact grouping."""
        if node is None:
            return ""
        if not node.is_operator:
            return str(node.value)
        return f"({self.traverse_ltr_grouped(node.left)} {node.value} {self.traverse_ltr_grouped(node.right)})"

    def traverse_lrt(self, node, result=None):
        if result is None:
            result = []
        if node:
            self.traverse_lrt(node.left, result)
            self.traverse_lrt(node.right, result)
            result.append(str(node.value))
        return result

    def _build_tree_canvas(self, node):
        """Builds a clean, spaced-out top-down tree with Unicode branch connectors."""
        if node is None:
            return [], 0, 0, 0

        label = node.display_label()
        w = len(label)
        gap = 3  # Extra horizontal padding between left and right subtrees

        # Leaf node
        if node.left is None and node.right is None:
            return [label], w, 1, w // 2

        # Left child only
        if node.right is None:
            lines, n, p, x = self._build_tree_canvas(node.left)
            root_pos = n + w // 2
            first_line = " " * n + label
            branch_line = " " * x + "┌" + "─" * (root_pos - x - 1) + "┘" + " " * (n + w - root_pos - 1)
            shifted = [line + " " * w for line in lines]
            return [first_line, branch_line] + shifted, n + w, p + 2, root_pos

        # Right child only
        if node.left is None:
            lines, n, p, x = self._build_tree_canvas(node.right)
            root_pos = w // 2
            target_pos = w + x
            first_line = label + " " * n
            branch_line = " " * root_pos + "└" + "─" * (target_pos - root_pos - 1) + "┐" + " " * (w + n - target_pos - 1)
            shifted = [" " * w + line for line in lines]
            return [first_line, branch_line] + shifted, n + w, p + 2, root_pos

        # Both left and right children
        left_lines, n, p, x = self._build_tree_canvas(node.left)
        right_lines, m, q, y = self._build_tree_canvas(node.right)

        total_width = n + gap + m
        root_pos = n + gap // 2
        right_anchor = n + gap + y

        # Center the root label over the gap
        label_start = max(0, root_pos - w // 2)
        if label_start + w > total_width:
            extra = (label_start + w) - total_width
            total_width += extra

        first_line = (
            " " * label_start
            + label
            + " " * max(0, total_width - label_start - w)
        )

        # Draw crisp Unicode T-junction branch: ┌───┴───┐
        left_span = max(0, root_pos - x - 1)
        right_span = max(0, right_anchor - root_pos - 1)
        branch_line = (
            " " * x
            + "┌"
            + "─" * left_span
            + "┴"
            + "─" * right_span
            + "┐"
            + " " * max(0, total_width - right_anchor - 1)
        )

        if p < q:
            left_lines += [" " * n] * (q - p)
        elif q < p:
            right_lines += [" " * m] * (p - q)

        merged = [a + " " * gap + b for a, b in zip(left_lines, right_lines)]
        return [first_line, branch_line] + merged, total_width, max(p, q) + 2, root_pos

    def display_tree(self, root):
        lines, width, _, _ = self._build_tree_canvas(root)
        border_width = max(width + 4, 36)
        print("┌" + "─" * border_width + "┐")
        for line in lines:
            print("│  " + line.ljust(border_width - 2) + "│")
        print("└" + "─" * border_width + "┘")

    def run(self) -> None:
        print("\n╔══════════════════════════════════════════════╗")
        print("║      INTERACTIVE BINARY EXPRESSION TREE      ║")
        print("╚══════════════════════════════════════════════╝")
        print("Supports numbers, variables (e.g., A, B, C), and operators (+, -, *, /, ^).")

        while True:
            expr = input("\nEnter expression (or 'q' to return to Main Menu): ").strip()
            if expr.lower() == "q":
                print("Returning to Main Menu...")
                break
            if not expr:
                continue

            try:
                root = self.parse_expression(expr)
                if not root:
                    print("[!] Invalid expression. Please try again.")
                    continue

                print("\n--- Expression Tree Diagram ---")
                self.display_tree(root)
                print("\n--- Traversals ---")
                print(f"  TLR [Preorder]          : {' '.join(self.traverse_tlr(root))}")
                print(f"  LTR [Inorder - Raw]     : {' '.join(self.traverse_ltr(root))}")
                print(f"  LTR [Inorder - Grouped] : {self.traverse_ltr_grouped(root)}")
                print(f"  LRT [Postorder]         : {' '.join(self.traverse_lrt(root))}")
                result = self.evaluate_tree(root)
                if result is not None:
                    # Format cleanly (show integer if whole number, otherwise round nicely)
                    formatted = int(result) if result.is_integer() else round(result, 6)
                    print(f"\n--- Evaluation Result ---\n  Value = {formatted}")
            except Exception as e:
                print(f"[!] Error: {e}")
