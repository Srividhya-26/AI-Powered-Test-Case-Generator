import re
import spacy

nlp = spacy.load("en_core_web_sm")

def extract_requirements(text):
    doc = nlp(text)
    actor, action, condition, outcome = "", "", "", ""

    for token in doc:
        if token.dep_ == "nsubj":
            actor = token.text
        if token.pos_ == "VERB":
            action = token.lemma_

    pattern = re.search(r"(if|when) (.*?)(then|,)(.*)", text, re.IGNORECASE)
    if pattern:
        condition = pattern.group(2).strip()
        outcome = pattern.group(4).strip()

    return {
        "actor": actor,
        "action": action,
        "condition": condition,
        "outcome": outcome
    }

if __name__ == "__main__":
    text = "If a service crashes, then it should restart within 10 seconds."
    print(extract_requirements(text))
