from smalltalk import small_talk

# Greetings
for phrase in ("hi", "Hello!", "vanakkam", "good morning"):
    reply = small_talk(phrase)
    assert reply is not None, f"Expected greeting reply for {phrase!r}"
    assert any(
        word in reply.lower() for word in ("hello", "hi", "hey", "vanakkam", "good morning")
    ), f"Reply missing greeting word for {phrase!r}: {reply!r}"

# How are you
assert small_talk("how are you?") is not None

# Thanks
assert small_talk("thanks") is not None
assert small_talk("thank you so much") is not None

# Bye
assert small_talk("bye") is not None

# Identity and help
assert small_talk("who are you") is not None
assert small_talk("what can you do") is not None

# Off-topic chat
joke_reply = small_talk("tell me a joke")
assert joke_reply is not None
assert "college questions" in joke_reply.lower(), joke_reply

# Must NOT trigger small talk
assert small_talk("which hostel rules apply") is None
assert small_talk("when is the library open") is None
assert small_talk("") is None

print("All small-talk checks passed.")
