from exact import ExactPinLookup
from semantic import SemanticPinSearch

# (category, question, correct pin number)
TESTS = [
    ("numeric",    "What is pin 3?", 3),
    ("numeric",    "What is pin 7?", 7),
    ("numeric",    "What does pin number 6 do?", 6),
    ("numeric",    "Tell me about pin 5", 5),
    ("name",       "Which pin is GND?", 4),
    ("name",       "Which pin is VCC?", 8),
    ("name",       "Where is OUT2?", 7),
    ("paraphrase", "Where do I connect the positive power supply?", 8),
    ("paraphrase", "Which pin is the ground?", 4),
    ("paraphrase", "Which pin is the output of the first amplifier?", 1),
    ("paraphrase", "Which pin is the non-inverting input of the second op-amp?", 5),
    ("paraphrase", "Tell me about the 6th pin", 6),
]


def main():
    exact = ExactPinLookup()
    semantic = SemanticPinSearch()

    stats = {}  # category -> [exact_correct, semantic_correct, hybrid_correct, total]
    print(f"{'Question':<62}{'Exact':<9}{'Semantic':<10}{'Hybrid':<8}")
    print("-" * 89)

    for category, question, expected in TESTS:
        e = exact.answer(question)
        e_ok = e is not None and e["number"] == expected

        s_pin, _score = semantic.search(question, k=1)[0]
        s_ok = s_pin["number"] == expected

        # Hybrid: trust exact lookup when it understands the question, else fall back
        h_ok = e_ok if e is not None else s_ok

        row = stats.setdefault(category, [0, 0, 0, 0])
        row[0] += e_ok
        row[1] += s_ok
        row[2] += h_ok
        row[3] += 1

        mark = lambda ok: "PASS" if ok else "FAIL"
        print(f"{question:<62}{mark(e_ok):<9}{mark(s_ok):<10}{mark(h_ok):<8}")

    print("\nAccuracy by category")
    print(f"{'Category':<12}{'Exact':<9}{'Semantic':<10}{'Hybrid':<8}")
    for category, (ec, sc, hc, total) in stats.items():
        print(f"{category:<12}{ec}/{total:<7}{sc}/{total:<8}{hc}/{total:<6}")

    totals = [sum(r[i] for r in stats.values()) for i in range(4)]
    print(f"{'OVERALL':<12}{totals[0]}/{totals[3]:<7}{totals[1]}/{totals[3]:<8}{totals[2]}/{totals[3]:<6}")


if __name__ == "__main__":
    main()
