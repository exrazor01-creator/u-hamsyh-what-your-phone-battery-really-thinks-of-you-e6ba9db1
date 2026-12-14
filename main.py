"""What Your Phone Battery Really Thinks of You. Gate: 1-200 chars,
25 words or fewer, voice of a battery at 3%.

Candidates:
1. "I warned you at 20, 10, and 5 percent; you treated each like a
   season finale cliffhanger." (18 words) -- deadpan witness, one
   specific modern habit, no stacked complaints.
2. "Three percent left, and you spent me on 400 photos of lunch."
   -- vivid, but the cliffhanger line has the sharper turn.
3. "Tell my charger I waited." -- punchy, too little story.
Winner: 1. The battery watched you ignore it three times.
"""

LINE = (
    "I warned you at 20, 10, and 5 percent; you treated each "
    "like a season finale cliffhanger."
)
MAX_CHARS = 200
MAX_WORDS = 25


import os


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert len(LINE.split()) <= MAX_WORDS, len(LINE.split())
    assert LINE.strip() == LINE and "\n" not in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
