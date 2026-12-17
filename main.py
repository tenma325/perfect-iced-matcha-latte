"""グラム表記だけで書き切る、アイス抹茶ラテ一杯の設計図。

計量スプーンの「だいたい」では味が毎回ぶれてしまうので、
このレシピは全ての材料をグラムで固定した。抹茶3グラムに
水60グラムという比率は、ミルクと氷に負けない濃さを
保ちながら、青臭さだけが立つ事態を避けるための落とし所だ。
水温は75度。沸騰水は抹茶の香りを飛ばし、苦味と渋味だけを
残すことが知られているため、この一点だけは譲らない条件
としてレシピの最後に置いた。注ぎ方にも理由がある。
スプーンの背を伝わせるのは、抹茶液の勢いを殺して
ミルクの上に静かに広げるためで、層はその結果として生まれる。
プログラムは、文字数の上限、グラム表記の並び、泡立てと
層作りの記述、水温のコツの有無を検査してから書き出す。
"""

from pathlib import Path

ENTRY = (
    "Iced Matcha Latte (1 glass): Whisk 3g ceremonial matcha with 60g water "
    "at 75C until frothy and lump-free. Stir in 8g honey. Fill a glass with "
    "ice, pour in 120g cold milk, then slowly pour the matcha over the back "
    "of a spoon so it layers on top. Tip: keep the water at 75C, never "
    "boiling, or the matcha turns bitter and dull."
)


def weigh_ins(text: str) -> list[int]:
    """Extract every gram figure from the recipe, left to right.

    Scanning character by character, the helper collects a
    run of digits whenever it is closed by the letter g,
    which yields the matcha, water, honey and milk amounts
    in the order a cook would weigh them out on a scale.
    """
    found: list[int] = []
    pending = ""
    for ch in text:
        if ch.isdigit():
            pending += ch
        elif ch == "g" and pending:
            found.append(int(pending))
            pending = ""
        else:
            pending = ""
    return found


def label_for(text: str = ENTRY) -> str:
    """Build a compact label from the amounts and the length.

    Joining the four weigh-ins with dashes and appending
    the character count means any quiet edit to a quantity
    or a word shows up as a different label in the output.
    """
    parts = "-".join(str(n) for n in weigh_ins(text))
    return f"latte[{parts}]len{len(text)}"


def strength_comment() -> str:
    """State the one-to-twenty logic behind the base mixture.

    Sixty grams of water against three grams of matcha is
    deliberately strong for a drink that will be diluted:
    ice melts, milk softens, and the green layer still has
    to taste like matcha when it reaches the straw.
    """
    return "Base ratio 1:20, mixed strong on purpose for ice and milk."


def spoon_comment() -> str:
    """Explain the spoon pour in one practical sentence.

    A free-falling stream punches through the milk and the
    two liquids marry into one pale green; a slowed stream
    spreads sideways instead, and that sideways spread is
    precisely what a visible layer is made of.
    """
    return "Slow the pour over a spoon and the matcha spreads sideways instead of sinking."


def main() -> None:
    assert len(ENTRY) <= 500, len(ENTRY)
    assert weigh_ins(ENTRY) == [3, 60, 8, 120], weigh_ins(ENTRY)
    assert "Whisk" in ENTRY and "layers" in ENTRY and "75C" in ENTRY
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(label_for())
    print(strength_comment())
    print(spoon_comment())
    print(f"entry written: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
