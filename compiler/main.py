from pathlib import Path

from compiler.lexer.lexer import Lexer
from compiler.parser.parser import Parser
from compiler.runtime.interpreter import Interpreter

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "examples" / "hello.love"

source = SOURCE.read_text(encoding="utf-8")

lexer = Lexer(source)
tokens = lexer.tokenize()

parser = Parser(tokens)
program = parser.parse()

interpreter = Interpreter()
interpreter.run(program)