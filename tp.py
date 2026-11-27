
def is_letter(c):
    return ("a" <= c <= "z") or ("A" <= c <= "Z")


def is_digit(c):
    return "0" <= c <= "9"


# 1. Automaton for integers
def recognize_integer(word):
    if word == "":
        return None

    state = "q0"

    for c in word:
        if state == "q0":
            if is_digit(c):
                state = "q1"
            else:
                return None

        elif state == "q1":
            if is_digit(c):
                state = "q1"
            else:
                return None

    return "INTEGER" if state == "q1" else None


# 2. Automaton for real numbers
def recognize_real(word):
    if word == "":
        return None

    state = "q0"

    for c in word:
        if state == "q0":
            if is_digit(c):
                state = "q1"
            else:
                return None

        elif state == "q1":
            if is_digit(c):
                state = "q1"
            elif c == ".":
                state = "q2"
            else:
                return None

        elif state == "q2":
            if is_digit(c):
                state = "q3"
            else:
                return None

        elif state == "q3":
            if is_digit(c):
                state = "q3"
            else:
                return None

    return "REAL" if state == "q3" else None


# 3. Automaton for identifiers
def recognize_identifier(word):
    if word == "":
        return None

    state = "q0"

    for c in word:
        if state == "q0":
            if is_letter(c) or c == "_":
                state = "q1"
            else:
                return None

        elif state == "q1":
            if is_letter(c) or is_digit(c) or c == "_":
                state = "q1"
            else:
                return None

    return "IDENTIFIER" if state == "q1" else None


# 4. Automata for reserved words
def recognize_if(word):
    return "IF" if word == "if" else None


def recognize_else(word):
    return "ELSE" if word == "else" else None


def recognize_float(word):
    return "FLOAT" if word == "float" else None


def recognize_double(word):
    return "DOUBLE" if word == "double" else None


# 5. Test function for all automata
def test_all_automates():

    tests = [
        "25", "100", "3.14", "0.5",
        "total", "_value", "x2", "2value",
        "if", "else", "float", "double",
        "iff", "else1", "12.", ".5", "12a", ""
    ]

    automates = [
        ("INTEGER", recognize_integer),
        ("REAL", recognize_real),
        ("IDENTIFIER", recognize_identifier),
        ("IF", recognize_if),
        ("ELSE", recognize_else),
        ("FLOAT", recognize_float),
        ("DOUBLE", recognize_double),
    ]

    for word in tests:
        accepted_as = []

        for name, automate in automates:
            if automate(word) is not None:
                accepted_as.append(name)

        result = ", ".join(accepted_as) if accepted_as else "REJECT"

        print(f"{word!r:10} -> {result}")


# 6. Run the tests
test_all_automates()