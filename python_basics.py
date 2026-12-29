"""The Kaggle Learn Python course, turned into tested functions.

Covers arithmetic, functions, booleans and conditionals, lists, loops and list
comprehensions, string methods, dictionaries, and importing a library.
"""
import math


def rectangle_area(width: float, height: float) -> float:
    """Arithmetic with arguments."""
    return width * height


def sign_of(value: float) -> str:
    """Booleans and conditionals."""
    if value > 0:
        return "positive"
    if value < 0:
        return "negative"
    return "zero"


def top_n(scores: list, n: int) -> list:
    """Lists, slicing and sorted()."""
    return sorted(scores, reverse=True)[:n]


def evens(numbers: list) -> list:
    """Loops turned into a comprehension."""
    return [n for n in numbers if n % 2 == 0]


def clean_words(sentence: str) -> list:
    """String methods."""
    return [w.strip(".,!?").lower() for w in sentence.split() if w.strip(".,!?")]


def word_lengths(sentence: str) -> dict:
    """Dictionaries built from a loop."""
    return {word: len(word) for word in clean_words(sentence)}


def circle_area(radius: float) -> float:
    """Importing a library (math) and rounding."""
    return round(math.pi * radius ** 2, 2)


if __name__ == "__main__":
    print(rectangle_area(3, 4), sign_of(-2), top_n([5, 9, 1], 2))
    print(evens([1, 2, 3, 4]), word_lengths("Hello, world!"), circle_area(2))
