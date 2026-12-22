from pathlib import Path
import re
def task9(filename):
    text = Path(filename).read_text(encoding="utf-8")
    text = text.lower()
    text = re.sub(r"<[^>]*>", " ", text)
    text = re.sub(r"[^а-яё\s]", " ", text)
    words = text.split()
    result = {}
    for word in words:
        if word in result:
            result[word] += 1
        else:
            result[word] = 1
    return dict(sorted(result.items()))
print(task9("LR11/input.txt"))
print(task9("LR11/literature.txt"))