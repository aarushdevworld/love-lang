import token
from turtle import left

from compiler.lexer.love_token import TokenType
from compiler.parser.ast import *


class Parser:

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    # ==========================================
    # Helpers
    # ==========================================

    def current(self):
        return self.tokens[self.position]

    def advance(self):
        self.position += 1

    def expect(self, token_type):

        token = self.current()

        if token.type != token_type:
            raise Exception(
                f"Expected {token_type.name}, got {token.type.name}"
            )

        self.advance()
        return token

    # ==========================================
    # Program
    # ==========================================

    def parse(self):

        package = self.parse_package()

        functions = []

        while self.current().type != TokenType.EOF:
            functions.append(
                self.parse_function()
            )

        return Program(package, functions)

    # ==========================================
    # Package
    # ==========================================

    def parse_package(self):

        self.expect(TokenType.PACKAGE)

        name = self.expect(TokenType.IDENTIFIER)

        return Package(name.value)

    # ==========================================
    # Function
    # ==========================================

    def parse_function(self):

        self.expect(TokenType.FN)

        name = self.expect(TokenType.IDENTIFIER)

        self.expect(TokenType.LEFT_PAREN)
        self.expect(TokenType.RIGHT_PAREN)

        self.expect(TokenType.LEFT_BRACE)

        body = []

        while self.current().type != TokenType.RIGHT_BRACE:
            body.append(
                self.parse_statement()
            )

        self.expect(TokenType.RIGHT_BRACE)

        return Function(name.value, body)

    # ==========================================
    # Statements
    # ==========================================

    def parse_statement(self):

        token = self.current()

        if token.type == TokenType.LET:
            return self.parse_variable()

        if token.type == TokenType.LOVE:
            return self.parse_love()

        if token.type == TokenType.IF:
            return self.parse_if()
        
        raise Exception(
            f"Unknown statement: {token}"
        )

    # ==========================================
    # Variable
    # ==========================================

    def parse_variable(self):

        self.expect(TokenType.LET)

        name = self.expect(TokenType.IDENTIFIER)

        self.expect(TokenType.ASSIGN)

        value = self.parse_expression()

        return VariableDeclaration(
            name.value,
            value
        )

    # ==========================================
    # love(...)
    # ==========================================

    def parse_love(self):

        self.expect(TokenType.LOVE)

        self.expect(TokenType.LEFT_PAREN)

        expression = self.parse_expression()

        self.expect(TokenType.RIGHT_PAREN)

        return Love(expression)
    
    # =====================================
# if Statement
# =====================================

    def parse_if(self):

        self.expect(TokenType.IF)

        self.expect(TokenType.LEFT_PAREN)

        condition = self.parse_expression()

        self.expect(TokenType.RIGHT_PAREN)

        self.expect(TokenType.LEFT_BRACE)

        body = []

        while self.current().type != TokenType.RIGHT_BRACE:

            body.append(
                self.parse_statement()
            )

        self.expect(TokenType.RIGHT_BRACE)

        return IfStatement(
            condition,
            body,
            []
        )


    # ==========================================
    # Expressions
    # ==========================================

    def parse_expression(self):

        left = self.parse_primary()

        while self.current().type in (

            TokenType.PLUS,
            TokenType.MINUS,
            TokenType.STAR,
            TokenType.SLASH,

            TokenType.EQUAL,
            TokenType.NOT_EQUAL,

            TokenType.GREATER,
            TokenType.GREATER_EQUAL,

            TokenType.LESS,
            TokenType.LESS_EQUAL,

        ):

            operator = self.current().value

            self.advance()

            right = self.parse_primary()

            if operator in (
                "==",
                "!=",
                ">",
                ">=",
                "<",
                "<="
            ):

                left = ComparisonExpression(
                    left,
                    operator,
                    right
                )

            else:

                left = BinaryExpression(
                    left,
                    operator,
                    right
                )

        return left

    # ==========================================
    # Primary Expressions
    # ==========================================

    def parse_primary(self):

        token = self.current()

        if token.type == TokenType.STRING:

            self.advance()

            return StringLiteral(token.value)

        if token.type == TokenType.NUMBER:

            self.advance()

            return NumberLiteral(float(token.value))
        if token.type == TokenType.DEAR:

            self.advance()

            self.expect(TokenType.LEFT_PAREN)

            prompt = self.parse_expression()

            self.expect(TokenType.RIGHT_PAREN)

            return Dear(prompt)
        
        if token.type == TokenType.IDENTIFIER:

            self.advance()

            return VariableReference(token.value)

        raise Exception(
            f"Unexpected token {token}"
        )