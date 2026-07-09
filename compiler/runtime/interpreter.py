from compiler.parser.ast import *


class Interpreter:

    def __init__(self):
        # Store all variables here
        self.variables = {}

    def run(self, program):

        print("❤️ Love Interpreter Started\n")

        for function in program.functions:

            if function.name == "main":
                self.execute(function)

    def execute(self, function):

        for statement in function.body:
            self.execute_statement(statement)

    def execute_statement(self, statement):

    # -------------------------
    # Variable Declaration
    # -------------------------

        if isinstance(statement, VariableDeclaration):

            self.variables[statement.name] = self.evaluate(statement.value)
            return

    # -------------------------
    # love(...)
    # -------------------------

        if isinstance(statement, Love):

            print(self.evaluate(statement.expression))
            return

    # -------------------------
    # if
    # -------------------------

        if isinstance(statement, IfStatement):

            if self.evaluate(statement.condition):

                for stmt in statement.then_body:

                    self.execute_statement(stmt)

            return

    def evaluate(self, expression):
        # -------------------------
        # dear()
        # -------------------------

        if isinstance(expression, Dear):

            prompt = self.evaluate(expression.prompt)

            return input(prompt)

        # -------------------------
        # String Literal
        # -------------------------

        if isinstance(expression, StringLiteral):

            return expression.value

        # -------------------------
        # Number Literal
        # -------------------------

        if isinstance(expression, NumberLiteral):

            value = expression.value

            if value.is_integer():
                return int(value)

            return value

        # -------------------------
        # Variable Reference
        # -------------------------

        if isinstance(expression, VariableReference):

            if expression.name not in self.variables:

                raise Exception(
                    f"Undefined variable '{expression.name}'"
                )

            return self.variables[expression.name]

        # -------------------------
        # Comparison Expression
        # -------------------------

        if isinstance(expression, ComparisonExpression):

            left = self.evaluate(expression.left)
            right = self.evaluate(expression.right)

            if expression.operator == "==":
                return left == right

            if expression.operator == "!=":
                return left != right

            if expression.operator == ">":
                return left > right

            if expression.operator == ">=":
                return left >= right

            if expression.operator == "<":
                return left < right

            if expression.operator == "<=":
                return left <= right

            raise Exception(
                f"Unknown comparison operator '{expression.operator}'"
            )

        # -------------------------
        # Binary Expression
        # -------------------------

        if isinstance(expression, BinaryExpression):

            left = self.evaluate(expression.left)
            right = self.evaluate(expression.right)

            if expression.operator == "+":
                return left + right

            if expression.operator == "-":
                return left - right

            if expression.operator == "*":
                return left * right

            if expression.operator == "/":
                return left / right

            raise Exception(
                f"Unknown binary operator '{expression.operator}'"
            )

        raise Exception(
            f"Unknown expression '{type(expression).__name__}'"
        )