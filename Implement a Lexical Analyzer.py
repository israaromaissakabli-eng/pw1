import re

# Keywords
KEYWORDS = {"if", "else", "while", "int", "float"}

# Token specification
TOKEN_SPECIFICATION = [

    ("REAL", r"\d+\.\d+"),

    ("INTEGER", r"\d+"),

    ("IDENTIFIER", r"[A-Za-z_][A-Za-z0-9_]*"),

    ("OPERATOR", r"==|!=|<=|>=|[+\-*/<>]"),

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

        if token_type == "WHITESPACE":
            continue

        if token_type == "INVALID":
            print("Lexical Error:", lexeme)
            continue

        if token_type == "IDENTIFIER" and lexeme in KEYWORDS:
            token_type = "KEYWORD"

        tokens.append((token_type, lexeme))

    return tokens


# Main program
source = "int total = 10 + value;"

print("LEXICAL ANALYSIS")

tokens = lexical_analysis(source)

for token in tokens:
    print(token)