import re


HINGLISH_WORDS = {
    "kya", "hai", "hain", "ka", "ki", "ke",
    "ko", "kaise", "kyun", "kyu", "kab",
    "kahan", "kahaan", "mein", "me",
    "mujhe", "mujhko", "aap", "ap",
    "tum", "tumhe", "hum", "ham",
    "yeh", "ye", "woh", "wo",
    "iska", "iske", "uska", "uske",
    "batao", "bataye", "samjhao", "samjha",
    "karo", "karna", "karne",
    "chahiye", "sakta", "sakti",
    "hota", "hoti", "hote",
    "acha", "achha", "accha",
    "bahut", "abhi", "phir",
    "kyunki", "lekin", "agar",
    "toh", "to", "aur"
}


def contains_hindi_script(text):
    """Check whether the text contains Devanagari characters."""

    return any(
        "\u0900" <= char <= "\u097F"
        for char in text
    )


def detect_language(text):
    """
    Detect whether the input is English, Hindi, or Hinglish.
    """

    text = text.strip()

    if not text:
        return "english"

    # Hindi written in Devanagari
    if contains_hindi_script(text):
        return "hindi"

    # Words written using Roman script
    words = re.findall(r"[a-zA-Z]+", text.lower())

    if not words:
        return "english"

    hinglish_count = sum(
        word in HINGLISH_WORDS
        for word in words
    )

    # If enough Hindi-style words are present,
    # classify it as Hinglish.
    if hinglish_count >= 1:
        return "hinglish"

    return "english"