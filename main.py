import os

# Grandma's funniest one-liner text, gate cap 120 characters.
line = (
    "Dear, I asked Siri for a boyfriend and she sent a soup recipe, "
    "so apparently I am dating soup now lol. Love, Grandma"
)


def check(text):
    assert text == text.strip() and "\n" not in text
    assert 1 <= len(text) <= 120, len(text)
    assert text.startswith("Dear,") and text.endswith("Grandma")
    return text


line = check(line)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(len(line), "chars")
