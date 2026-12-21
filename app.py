from pathlib import Path
import re
from flask import Flask, render_template, request
from smalltalk import small_talk

app = Flask(__name__)

FAQ_PATH = Path(__file__).parent / "data" / "faq.md"

STOPWORDS = {
    "a", "about", "am", "an", "and", "are", "at", "be", "by", "can", "do",
    "does", "did", "for", "from", "get", "how", "i", "in", "is", "it", "me",
    "my", "of", "on", "or", "our", "please", "tell", "that", "the", "this",
    "to", "what", "when", "where", "which", "who", "why", "will", "with", "you",
}


def tokenize(text):
    """Extract lowercase normalized keywords from text, ignoring common stopwords."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    tokens = set()
    for word in words:
        if word in STOPWORDS:
            continue
        if len(word) > 3 and word.endswith("s"):
            word = word[:-1]
        tokens.add(word)
    return tokens


def load_faq(path=FAQ_PATH):
    """Read FAQ sections from a markdown file."""
    sections = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            sections.append({"title": line[3:].strip(), "text": ""})
        elif sections and line.strip():
            old = sections[-1]["text"]
            sections[-1]["text"] = (old + " " + line.strip()).strip()
    return sections


def find_answer(question, sections):
    """Return (answer, source, reply_class) for the best matching FAQ section."""
    q_tokens = tokenize(question)
    if not q_tokens:
        return (
            "Please enter a question so I can check the college FAQ.",
            "",
            "error",
        )

    best_score = 0
    best_section = None
    for section in sections:
        title_tokens = tokenize(section["title"])
        text_tokens = tokenize(section["text"])
        score = 2 * len(q_tokens & title_tokens) + len(q_tokens & text_tokens)
        if score > best_score:
            best_score = score
            best_section = section

    if best_section is None or best_score == 0:
        return (
            "Sorry, I could not find an answer in the college FAQ. Please contact the college office.",
            "",
            "unknown",
        )

    return best_section["text"], best_section["title"], ""


@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    answer = ""
    source = ""
    reply_class = ""
    if request.method == "POST":
        question = request.form.get("question", "").strip()
        sections = load_faq()
        answer, source, reply_class = find_answer(question, sections)

        if reply_class == "" and source:
            cleaned = " ".join(re.sub(r"[^a-z0-9\s]", " ", question.lower()).split())
            for prefix in (
                "good morning", "good afternoon", "good evening",
                "vanakkam", "hello", "hey", "hii", "hi",
            ):
                if cleaned.startswith(prefix + " "):
                    answer = f"{'Vanakkam' if prefix == 'vanakkam' else 'Hello'}! {answer}"
                    break
        elif question and reply_class in ("unknown", "error"):
            chat_reply = small_talk(question)
            if chat_reply:
                answer, source, reply_class = chat_reply, "", ""
    return render_template(
        "index.html",
        question=question,
        answer=answer,
        source=source,
        reply_class=reply_class,
    )


if __name__ == "__main__":
    app.run(debug=True)
