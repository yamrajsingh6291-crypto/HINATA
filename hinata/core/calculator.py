import ast
import operator
import re
import math


class SmartCalculator:

    OPS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
        ast.UAdd: operator.pos,
        ast.USub: operator.neg,
    }

    def calculate_node(self, node):
        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, float):
                raise ValueError("Invalid number")
            return node.value

        if isinstance(node, ast.BinOp):
            op_type = type(node.op)

            if op_type not in self.OPS:
                raise ValueError("Invalid operator")

            left = self.calculate_node(node.left)
            right = self.calculate_node(node.right)

            if op_type is ast.Pow and abs(right) > 100:
                raise ValueError("Power too large")

            result = self.OPS[op_type](left, right)

        elif isinstance(node, ast.UnaryOp):
            op_type = type(node.op)

            if op_type not in self.OPS:
                raise ValueError("Invalid operator")

            result = self.OPS[op_type](
                self.calculate_node(node.operand)
            )

        else:
            raise ValueError("Invalid expression")

        if isinstance(result, complex):
            raise ValueError("Invalid result")

        if not math.isfinite(result):
            raise ValueError("Result too large")

        if abs(result) > 10**15:
            raise ValueError("Result too large")

        return result

    def calculate(self, message):
        text = message.lower().strip()

        text = re.sub(
            r"\b(kitna hota hai|kitna hai|calculate|solve|"
            r"what is|equals|equal to)\b",
            "",
            text
        )

        text = text.replace("×", "*")
        text = text.replace("÷", "/")
        text = text.replace("plus", "+")
        text = text.replace("minus", "-")
        text = text.replace("into", "*")
        text = text.replace("multiplied by", "*")
        text = text.replace("divided by", "/")

        text = text.strip().rstrip(" ?!.,")

        if not text or not re.fullmatch(
            r"[0-9+\-*/().%\s]+", text
        ):
            return None

        try:
            tree = ast.parse(text, mode="eval")
            result = self.calculate_node(tree.body)

            if isinstance(result, float) and result.is_integer():
                result = int(result)

            return str(result)

        except (ValueError, TypeError, ZeroDivisionError,
                OverflowError, SyntaxError):
            return None
