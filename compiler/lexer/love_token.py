from enum import Enum, auto
from dataclasses import dataclass


class TokenType(Enum):

    # Special
    EOF = auto()
    NEWLINE = auto()

    # Identifiers & Literals
    IDENTIFIER = auto()
    NUMBER = auto()
    STRING = auto()

    # Keywords
    PACKAGE = auto()
    USE = auto()

    FN = auto()

    LET = auto()
    MUT = auto()
    CONST = auto()

    IF = auto()
    ELSE = auto()

    FOR = auto()
    WHILE = auto()

    RETURN = auto()

    TRUE = auto()
    FALSE = auto()

    LOVE = auto()
    DEAR = auto()

    # Symbols
    LEFT_PAREN = auto()
    RIGHT_PAREN = auto()

    LEFT_BRACE = auto()
    RIGHT_BRACE = auto()

    LEFT_BRACKET = auto()
    RIGHT_BRACKET = auto()

    COMMA = auto()
    DOT = auto()
    COLON = auto()
    SEMICOLON = auto()

    # Operators
    PLUS = auto()
    MINUS = auto()
    STAR = auto()
    SLASH = auto()
    PERCENT = auto()

    ASSIGN = auto()

    EQUAL = auto()
    NOT_EQUAL = auto()

    GREATER = auto()
    GREATER_EQUAL = auto()

    LESS = auto()
    LESS_EQUAL = auto()

    NOT = auto()

    AND = auto()
    OR = auto()


@dataclass
class Token:

    type: TokenType
    value: str
    line: int
    column: int

    def __repr__(self):

        return f"{self.type.name}({self.value}) [{self.line}:{self.column}]"
KEYWORDS = {

    "package": TokenType.PACKAGE,
    "use": TokenType.USE,

    "fn": TokenType.FN,

    "let": TokenType.LET,
    "mut": TokenType.MUT,
    "const": TokenType.CONST,

    "if": TokenType.IF,
    "else": TokenType.ELSE,

    "for": TokenType.FOR,
    "while": TokenType.WHILE,

    "return": TokenType.RETURN,

    "true": TokenType.TRUE,
    "false": TokenType.FALSE,

    "love": TokenType.LOVE,
    "dear": TokenType.DEAR,

}