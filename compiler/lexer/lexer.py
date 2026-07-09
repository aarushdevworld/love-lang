from compiler.lexer.love_token import Token, TokenType, KEYWORDS


class Lexer:

    def __init__(self, source: str):

        self.source = source

        self.position = 0

        self.line = 1

        self.column = 1

        self.tokens = []

    # =====================================
    # Navigation
    # =====================================

    def current(self):

        if self.position >= len(self.source):
            return None

        return self.source[self.position]

    def peek(self):

        index = self.position + 1

        if index >= len(self.source):
            return None

        return self.source[index]

    def advance(self):

        char = self.current()

        if char is None:
            return

        self.position += 1

        if char == "\n":

            self.line += 1
            self.column = 1

        else:

            self.column += 1

    def match(self, expected):

        if self.current() != expected:
            return False

        self.advance()

        return True

    # =====================================
    # Token Helpers
    # =====================================

    def add_token(self, token_type, value):

        self.tokens.append(

            Token(

                token_type,

                value,

                self.line,

                self.column

            )

        )

    # =====================================
    # Main Entry
    # =====================================

    def tokenize(self):

        while self.current() is not None:

            char = self.current()

    # whitespace
            if char in " \t\r":
                self.advance()
                continue

            if char == "\n":
                self.advance()
                continue

    # identifiers / keywords
            if char.isalpha() or char == "_":
                self.identifier()
                continue

    # numbers
            if char.isdigit():
                self.number()
                continue

    # strings
            if char == '"':
                self.string()
                continue

    # operators & symbols
            if self.symbol():
                continue

            print(f"Unknown character: {char}")

            self.advance()

        self.add_token(
            TokenType.EOF,
            ""
        )

        return self.tokens

# =====================================
# Identifier
# =====================================

    def identifier(self):

        start = self.position

        while (
            self.current() is not None
            and (
                self.current().isalnum()
                or self.current() == "_"
            )
        ):

            self.advance()

        value = self.source[start:self.position]

        token_type = KEYWORDS.get(
            value,
            TokenType.IDENTIFIER
        )

        self.add_token(
            token_type,
            value
        )
    # =====================================
    # Symbols
    # =====================================

    # =====================================
# Symbols & Operators
# =====================================

    def symbol(self):

        char = self.current()

    # -------------------------
    # ==
    # -------------------------

        if char == "=":

            self.advance()

            if self.match("="):

                self.add_token(
                    TokenType.EQUAL,
                    "=="
                )

            else:

                self.add_token(
                    TokenType.ASSIGN,
                    "="
                )

            return True

    # -------------------------
    # !=
    # -------------------------

        if char == "!":

            self.advance()

            if self.match("="):

                self.add_token(
                    TokenType.NOT_EQUAL,
                    "!="
                )

            else:

                self.add_token(
                    TokenType.NOT,
                    "!"
                )

            return True

    # -------------------------
    # >
    # -------------------------

        if char == ">":

            self.advance()

            if self.match("="):

                self.add_token(
                    TokenType.GREATER_EQUAL,
                    ">="
                )

            else:

                self.add_token(
                    TokenType.GREATER,
                    ">"
                )

            return True

    # -------------------------
    # <
    # -------------------------

        if char == "<":

            self.advance()

            if self.match("="):

                self.add_token(
                    TokenType.LESS_EQUAL,
                    "<="
                )

            else:

                self.add_token(
                    TokenType.LESS,
                    "<"
                )

            return True

        symbols = {

            "(": TokenType.LEFT_PAREN,
            ")": TokenType.RIGHT_PAREN,

            "{": TokenType.LEFT_BRACE,
            "}": TokenType.RIGHT_BRACE,

            "[": TokenType.LEFT_BRACKET,
            "]": TokenType.RIGHT_BRACKET,

            "+": TokenType.PLUS,
            "-": TokenType.MINUS,
            "*": TokenType.STAR,
            "/": TokenType.SLASH,
            "%": TokenType.PERCENT,

            ",": TokenType.COMMA,
            ";": TokenType.SEMICOLON,

        }

        if char in symbols:

            self.add_token(
                symbols[char],
                char
            )

            self.advance()

            return True

        return False
    # =====================================
# Strings
# =====================================

    def string(self):

    # Skip opening quote
        self.advance()

        start = self.position

        while self.current() is not None and self.current() != '"':

            self.advance()

        if self.current() is None:

            raise Exception(
                f"Unterminated string at line {self.line}"
            )

        value = self.source[start:self.position]

    # Skip closing quote
        self.advance()

        self.add_token(
            TokenType.STRING,
            value
        )
    def number(self):

        start = self.position

        has_decimal = False

        while self.current() is not None:

            if self.current().isdigit():

                self.advance()
                continue

            if self.current() == "." and not has_decimal:

                has_decimal = True
                self.advance()
                continue

            break

        value = self.source[start:self.position]

        self.add_token(
            TokenType.NUMBER,
            value
        )