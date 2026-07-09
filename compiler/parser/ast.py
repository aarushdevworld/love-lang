from dataclasses import dataclass
from typing import List


class Node:
    pass


@dataclass
class Program(Node):
    package: "Package"
    functions: List["Function"]


@dataclass
class Package(Node):
    name: str


@dataclass
class Function(Node):
    name: str
    body: List[Node]


from dataclasses import dataclass

# ---------- Expressions ----------

class Expression:
    pass


@dataclass
class StringLiteral(Expression):
    value: str


@dataclass
class NumberLiteral(Expression):
    value: float


@dataclass
class VariableReference(Expression):
    name: str


# ---------- Statements ----------

@dataclass
class VariableDeclaration:
    name: str
    value: Expression

@dataclass
class Dear(Expression):
    prompt: Expression

@dataclass
class Love(Node):
    expression: Expression

@dataclass
class BinaryExpression(Expression):

    left: Expression
    operator: str
    right: Expression

class Node:
    pass


class Expression(Node):
    pass

@dataclass
class ComparisonExpression(Expression):

    left: Expression

    operator: str

    right: Expression

@dataclass
class IfStatement(Node):

    condition: Expression

    then_body: list

    else_body: list

