program = """
int x = 25;
float y = x + 3.5;
if (y > 20) {
    y = y - 1;
}
"""

import re

TOKEN_SPECIFICATION = [
    ("KEYWORD", r"\b(int|float|if|else|while)\b"),
    ("IDENTIFIER", r"[A-Za-z_][A-Za-z0-9_]*"),
    ("REAL", r"\d+\.\d+"),
    ("INTEGER", r"\d+"),
    ("RELATIONAL_OPERATOR", r"<=|>=|==|!=|<|>"),
    ("ARITHMETIC_OPERATOR", r"[+\-*/]"),
    ("ASSIGNMENT", r"="),
    ("SEPARATOR", r"[;,(){}]"),
    ("WHITESPACE", r"\s+"),
]

pattern = "|".join(
    f"(?P<{name}>{regex})"
    for name, regex in TOKEN_SPECIFICATION
)

print("LEXEMES AND TOKENS")

for match in re.finditer(pattern, program):
    token_type = match.lastgroup
    lexeme = match.group()

    if token_type != "WHITESPACE":
        print(lexeme, ":", token_type)