def greet(name):
    """Return a greeting for the given name.

    If the name is empty or only whitespace, greet the world instead.
    """
    cleaned = name.strip() if name else ""
    if not cleaned:
        cleaned = "World"
    return f"Hello, {cleaned}!"


if __name__ == "__main__":
    print(greet("World"))
