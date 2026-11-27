import re

patterns = {
    "Identifier": r"[A-Za-z_][A-Za-z0-9_]*",
    "Integer": r"\d+",
    "Real number": r"\d+\.\d+",
    "Addition operator": r"\+",
    "Relational operators": r"<=|>=|==|!=|<|>",
    "Assignment operator": r"=",
    "Separator": r"[;,(){}]"
}

examples = {
    "Identifier": "total",
    "Integer": "25",
    "Real number": "3.14",
    "Addition operator": "+",
    "Relational operators": ">=",
    "Assignment operator": "=",
    "Separator": ";"
}

print("TOKEN PATTERNS")

for name, regex in patterns.items():

    example = examples[name]

    if re.fullmatch(regex, example):
        print(name, ":", regex, "-> VALID")
    else:
        print(name, ":", regex, "-> INVALID")