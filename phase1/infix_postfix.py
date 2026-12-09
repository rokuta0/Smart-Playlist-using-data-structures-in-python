def precedence(operator):

    if operator in ("AND", "OR"):
        return 1

    if operator in (">", "<", ">=", "<=", "=="):
        return 2

    return 0


def is_operator(token):

    return token in (
        "AND",
        "OR",
        ">",
        "<",
        ">=",
        "<=",
        "=="
    )


def infix_to_postfix(expression):

    output = []
    stack = []

    tokens = expression.split()

    for token in tokens:

        if token == "(":
            stack.append(token)

        elif token == ")":

            while stack and stack[-1] != "(":
                output.append(stack.pop())

            if stack:
                stack.pop()

        elif is_operator(token):

            while (
                stack
                and stack[-1] != "("
                and precedence(stack[-1]) >= precedence(token)
            ):
                output.append(stack.pop())

            stack.append(token)

        else:
            output.append(token)

    while stack:
        output.append(stack.pop())

    return " ".join(output)


# Evaluate a postfix expression for a song
def evaluate_postfix(postfix_expression, song):

    stack = []

    tokens = postfix_expression.split()

    for token in tokens:

        if token not in (
            "AND",
            "OR",
            ">",
            "<",
            ">=",
            "<=",
            "=="
        ):

            if token == "rating":
                stack.append(song.rating)

            elif token == "genre":
                stack.append(song.genre)

            elif token == "artist":
                stack.append(song.artist)

            else:
                try:
                    stack.append(float(token))
                except ValueError:
                    stack.append(token)

        else:

            right = stack.pop()
            left = stack.pop()

            if token == "AND":
                result = left and right

            elif token == "OR":
                result = left or right

            elif token == ">":
                result = left > right

            elif token == "<":
                result = left < right

            elif token == ">=":
                result = left >= right

            elif token == "<=":
                result = left <= right

            elif token == "==":
                result = left == right

            stack.append(result)

    return stack.pop()


def filter_songs(songs, expression):

    postfix = infix_to_postfix(expression)

    result = []

    for song in songs:

        try:
            if evaluate_postfix(postfix, song):
                result.append(song)

        except (TypeError, ValueError):
            pass

    return result