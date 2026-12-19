from semantic import SemanticPinSearch

s = SemanticPinSearch()
questions = [
    "What does pin number 6 do?",
    "Which pin is the non-inverting input of the second op-amp?",
    "Tell me about the 6th pin",
]
for q in questions:
    print("\n" + q)
    for pin, score in s.search(q, k=3):
        print(f"  {score:.3f}  pin {pin['number']} {pin['name']}")
