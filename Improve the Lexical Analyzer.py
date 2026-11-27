import re
from collections import Counter

KEYWORDS = {"if", "else", "while", "int", "float"}

TOKEN_SPECIFICATION = [

    ("COMMENT", r"//[^\n]*"),

    ("REAL", r"\d+\.\d+"),

    ("INTEGER", r"\d+"),

    ("IDENTIFIER", r"[A-Za-z_][A-Za-z0-9_]*"),

    ("RELATIONAL_OPERATOR", r"<=|>=|==|!=|<|>"),

    ("ARITHMETIC_OPERATOR", r"[+\-*/]"),

    ("ASSIGNMENT", r"="),

    ("SEPARATOR", r"[;,(){}]"),

    ("WHITESPACE", r"\s+"),

    ("INVALID", r".")
]


def lexical_analysis(source_code):

    tokens = []

    pattern = "|".join(
        f"(?P<{name}>{regex})"
        for name, regex in TOKEN_SPECIFICATION
    )

    for match in re.finditer(pattern, source_code):

        token_type = match.lastgroup
        lexeme = match.group()

        line = source_code.count("\n", 0, match.start()) + 1

        last_newline = source_code.rfind(
            "\n", 0, match.start()
        )

        column = match.start() - last_newline

        if token_type in ("WHITESPACE", "COMMENT"):
            continue

        if token_type == "INVALID":

            print(
                f"Lexical Error: {lexeme} "
                f"Line: {line}, Column: {column}"
            )

            continue

        if token_type == "IDENTIFIER" and lexeme in KEYWORDS:
            token_type = "KEYWORD"

        tokens.append((token_type, lexeme, line))

    return tokens


# Source code
source = """
int x = 10; // initialize x
float y = 2.5;
"""


# Display tokens
print("========== TOKENS ==========")

tokens = lexical_analysis(source)

for token in tokens:
    print(token)


# Statistics
print("\n========== STATISTICS ==========")

statistics = Counter(token[0] for token in tokens)

for token_type, count in statistics.items():
    print(token_type, ":", count)

print("\nTotal tokens:", len(tokens))