"""
String utility functions for common text transformations.
Clean, simple, and well-documented.
"""


def reverse_string(text: str) -> str:
    """Reverse the characters in a string."""
    return text[::-1]


def count_vowels(text: str) -> int:
    """Count the number of vowels in a given string."""
    return sum(1 for char in text.lower() if char in "aeiou")


def is_palindrome(text: str) -> bool:
    """Check whether a string reads the same forwards and backwards."""
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def truncate(text: str, max_length: int = 50) -> str:
    """Shorten a string to max_length and add ellipsis if needed."""
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


def capitalize_words(text: str) -> str:
    """Capitalize the first letter of every word."""
    return " ".join(word.capitalize() for word in text.split())
