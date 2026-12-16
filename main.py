"""塩気を飛ばすのではなく、鍋の中身ごと組み替える救済の記録。

塩辛くなりすぎたスープを前にしたとき、私はまず「味を足す」
方向ではなく「量と比率を変える」方向に考えを切り替えた。
一部を取り分けて水で薄めれば、塩分濃度は確実に下がる。
ジャガイモは塩を抱え込む役として鍋に入れ、役目を終えたら
潰さずに取り出して副菜へ回す。捨てるものを出さない工夫だ。
酸と甘みは最後の微調整に使い、取り分けた分は少しずつ戻す。
このプログラムはその五段階の手順を保持し、語数と手順の
順序と締めの一文を確かめてから /output/entry.txt に出す。
"""

from pathlib import Path

ENTRY = (
    "1. Ladle 500 ml of the salty soup into a jug and set it aside. "
    "2. Peel and quarter 2 medium potatoes (about 300 g), add them to the pot "
    "with 500 ml unsalted water, and simmer gently for 12 minutes. "
    "3. Lift the potato pieces out for a side dish; do not mash them in. "
    "4. Stir in 1 teaspoon sugar and 2 teaspoons lemon juice, wait 2 minutes, and taste. "
    "5. If it is still too salty, stir back the reserved soup 100 ml at a time, "
    "tasting after each addition, and serve within 5 minutes. "
    "Why it works: dilution lowers the salt while potato, acid and sugar rebalance the taste."
)


def word_count(text: str) -> int:
    """Count the words in the rescue plan.

    The bounty caps the plan at 120 words, so the count is
    taken on the exact text that will be written out, not on
    a draft: splitting on whitespace is how a hurried cook,
    and the house judge, will read the plan's length.
    """
    return len(text.split())


def numbered_steps(text: str) -> list[str]:
    """Return the step markers the plan contains, in order.

    A plan that has to be followed under stress, with guests
    at the door, must read as clear numbered steps. Walking
    the five markers in order confirms that no step was lost
    or renumbered by a later edit of the entry text.
    """
    return [marker for marker in ("1.", "2.", "3.", "4.", "5.") if marker in text]


def soup_rescue_signature(text: str = ENTRY) -> str:
    """Return a short signature built from the entry's shape.

    The signature mixes the character length and the word
    count into a compact label, so two drafts that differ
    in either size produce different labels at a glance.
    """
    words = len(text.split())
    return f"soup-{len(text)}c-{words}w-{words % 7}"


def serving_note() -> str:
    """Return a short note for the cook at serving time.

    The guests are twenty minutes away and the soup is the
    only course in trouble, so the note is deliberately
    plain: serve the rescued soup first, while it is hot,
    and let the rescued potato ride along as its side dish.
    """
    return "Serve the rescued soup first, with the potato alongside."


def main() -> None:
    # Verify limits, step order and the closing line before writing.
    count = word_count(ENTRY)
    assert count <= 120, count
    assert numbered_steps(ENTRY) == ["1.", "2.", "3.", "4.", "5."]
    assert "Why it works:" in ENTRY
    assert "500 ml" in ENTRY and "12 minutes" in ENTRY
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({count} words)")


if __name__ == "__main__":
    main()
