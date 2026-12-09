
"""Simple text utility functions for testing PR risk assessment."""


def count_words(text: str) -> int:
    """Count the number of words in a sentence."""
    return len(text.split())


def reverse_text(text: str) -> str:
    """Reverse the given text."""
    return text[::-1]


def capitalize_text(text: str) -> str:
    """Capitalize the first letter of each word."""
    return text.title()


def get_text_summary(text: str) -> dict:
    """Generate a basic text summary."""
    return {
        "original_text": text,
        "word_count": count_words(text),
        "character_count": len(text),
        "capitalized_text": capitalize_text(text)
    }
