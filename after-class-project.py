URGENT_WORDS = {
    "refund": 3, "broken": 3, "late": 2, "missing": 2, "wrong": 2,
    "cancel": 2, "never": 2, "again": 1, "now": 1,
}
THRESHOLD = 4
PUNCTUATION = ".,!?:;\"'()"
TEST_MESSAGES = [
    ("My cake arrived broken and I want a refund now!", "URGENT"),
    ("The delivery is late again, and my order is missing", "URGENT"),
    ("Thank you, the cupcakes were delicious", "NORMAL"),
    ("Do you sell gluten free bread?", "NORMAL"),
    ("Can I cancel my order? I ordered the wrong size", "URGENT"),
    ("I never had a late delivery before, great service!", "NORMAL"),
]
def tokenize(message):
    return []
print("PART 1: Clean words")
print(tokenize("Where is my REFUND?!"))
def urgency_score(message):
    return 0
print("\nPART 2: Score")
print(urgency_score("My cake arrived broken and I want a refund now!"))
def label(message):
    return "NORMAL"
print("\nPART 3: Label")
print(label("Thank you, the cupcakes were delicious"))
print("\nPART 4: Test all messages")
mistakes = 0