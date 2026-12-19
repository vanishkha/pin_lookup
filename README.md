# Pin Lookup: Exact vs Semantic (LM358)

ElectroAI mini project #2. Compares dictionary lookup against vector search for answering pin questions about the LM358.

## Setup
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python compare.py

## Results (12 test questions)

Round 1 (original data, basic rules):

| | Exact | Semantic | Hybrid |
|---|---|---|---|
| Numeric | 4/4 | 3/4 | 4/4 |
| Name | 3/3 | 3/3 | 3/3 |
| Paraphrase | 0/5 | 3/5 | 3/5 |
| Overall | 7/12 | 9/12 | 10/12 |

Round 2 (ordinal rules + richer descriptions): see results_round2.txt

## Takeaways
- Exact lookup fails safe: when it doesn't understand, it returns nothing instead of guessing.
- Semantic search handles paraphrases but gives confident wrong answers, even on a simple numeric question.
- Hybrid (exact first, semantic fallback) scored best.
- Better data and extra rules improve both methods, but the remaining wrong answers show why hard facts need verified structured data.

## Files
- lm358.json: pinout data (verify against the datasheet)
- exact.py: dictionary and regex lookup
- semantic.py: embedding search (all-MiniLM-L6-v2)
- compare.py: test set and scoring
