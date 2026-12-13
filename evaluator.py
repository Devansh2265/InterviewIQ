import re
from collections import Counter

STOPWORDS = {
    "the","a","an","and","or","but","is","are","was","were","to","of","in","on","for",
    "with","by","as","at","this","that","it","be","can","will","would","should","from",
    "which","what","when","where","why","how","i","we","you","they","he","she","my","our",
    "their","has","have","had","do","does","did","than","then","also","into","using"
}

def tokenize(text):
    words = re.findall(r"[a-zA-Z][a-zA-Z0-9+#.]*", text.lower())
    return [w for w in words if w not in STOPWORDS and len(w) > 1]

def evaluate_answer(answer, keywords, ideal_points):
    tokens = tokenize(answer)
    token_set = set(tokens)
    matched = [k for k in keywords if any(
        k.lower() == t or k.lower() in answer.lower() for t in token_set
    )]
    missing = [k for k in keywords if k not in matched]
    coverage = len(matched) / max(len(keywords), 1)
    depth = min(len(tokens) / 90, 1)
    structure = 1 if re.search(r"\b(for example|because|therefore|first|second|finally|such as)\b", answer.lower()) else 0.45
    score = round(100 * (0.65 * coverage + 0.20 * depth + 0.15 * structure))
    score = max(5, min(score, 100))

    feedback = []
    if coverage >= 0.75:
        feedback.append("Good concept coverage: you included most of the expected concepts.")
    else:
        feedback.append("Improve concept coverage by explaining more of the key technical terms.")
    if depth < 0.45:
        feedback.append("Add depth: explain why the concept matters and include a practical example.")
    else:
        feedback.append("Your answer has a useful level of detail.")
    if structure < 1:
        feedback.append("Use a clearer structure: define the concept, explain the process, then give an example.")
    else:
        feedback.append("Your explanation uses helpful reasoning or sequencing.")
    if missing:
        feedback.append("Topics to revisit: " + ", ".join(missing[:5]) + ".")
    else:
        feedback.append("You covered all the listed key concepts.")
    return {"score": score, "matched": matched, "missing": missing,
            "feedback": feedback, "ideal_points": ideal_points}
