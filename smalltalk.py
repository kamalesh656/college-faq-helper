from pathlib import Path
import re

FAQ_PATH = Path(__file__).parent / "data" / "faq.md"


def small_talk(message):
    """Return a friendly small-talk reply string, or None if not small talk."""
    # Normalise: lowercase, remove punctuation, and split into whole words
    cleaned = re.sub(r"[^a-z0-9\s]", " ", message.lower())
    words = cleaned.split()

    # Empty messages or messages longer than 8 words are not pure small talk
    if not words or len(words) > 8:
        return None

    # Pad with spaces so phrase checks only match whole words
    padded = " " + " ".join(words) + " "

    # Read topic names dynamically from section titles in data/faq.md
    topics = [
        line[3:].strip()
        for line in FAQ_PATH.read_text(encoding="utf-8").splitlines()
        if line.startswith("## ")
    ]
    topics_text = ", ".join(topics)

    # b) How are you
    if any(p in padded for p in (" how are you doing ", " how are you ", " how r u ")):
        return "I'm doing great, thanks for asking! How can I help you today?"

    # c) Thanks
    if any(p in padded for p in (" thank you ", " thanks ", " thx ", " nandri ")):
        return "You're welcome! Ask me anything else about the college."

    # d) Bye
    if any(p in padded for p in (" goodbye ", " see you ", " bye ", " tata ")):
        return "Goodbye! Feel free to come back anytime you have a college question. 👋"

    # e) Who are you
    if any(p in padded for p in (" who are you ", " what are you ", " your name ")):
        return f"I'm JJ Chatbot, a helper for college students. I can help with {topics_text}."

    # f) What can you do / help
    if any(p in padded for p in (" what can you do ", " what can i ask ", " help ")):
        return f"I can answer questions about: {topics_text}."

    # a) Greetings (checked before group g so "good morning" is not caught by "good")
    greeting_map = [
        ("good morning", "Good morning!"),
        ("good afternoon", "Good afternoon!"),
        ("good evening", "Good evening!"),
        ("vanakkam", "Vanakkam!"),
        ("hello", "Hello!"),
        ("hey", "Hey!"),
        ("hii", "Hi!"),
        ("hi", "Hello!"),
    ]
    for phrase, reply_greeting in greeting_map:
        if f" {phrase} " in padded:
            return (
                f"{reply_greeting} I can help with library, exams, attendance, "
                "bus pass, hostel and certificates."
            )

    # h) Sorry
    if any(p in padded for p in (" my bad ", " sorry ")):
        return "No problem! What would you like to know?"

    # i) Off-topic chat (joke, sing, story, weather, etc.)
    if any(
        p in padded
        for p in (
            " joke ", " sing ", " story ", " weather ",
            " poem ", " dance ", " movie ", " song ", " riddle ",
        )
    ):
        return (
            "I'm not great at that, but I can help with college questions "
            f"about: {topics_text}."
        )

    # g) Short acknowledgements
    if any(p in padded for p in (" okay ", " ok ", " fine ", " cool ", " nice ", " good ")):
        return "Got it! Let me know if you have any questions about the college."

    return None
