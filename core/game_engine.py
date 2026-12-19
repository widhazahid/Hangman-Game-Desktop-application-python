import random
from collections import Counter
from string import ascii_lowercase

LEVELS = {"Easy": 8, "Medium": 6, "Hard": 4}


class HangmanEngine:
    """Run independent rounds with a shuffled bag per category."""

    def __init__(self, words: dict[str, dict[str, str]], streak: int = 0) -> None:
        """Initialize session totals and word bags."""
        self.words = words
        self.bags: dict[str, list[str]] = {}
        self.last: dict[str, str] = {}
        self.score = 0
        self.streak = streak

    def start(self, category: str, difficulty: str) -> None:
        """Draw one word, avoiding repeats across bag boundaries."""
        self.category, self.difficulty = category, difficulty
        bank = self.words[category]
        bag = self.bags.setdefault(category, [])
        if not bag:
            bag.extend(bank)
            random.shuffle(bag)
            if len(bag) > 1 and bag[-1] == self.last.get(category):
                bag[0], bag[-1] = bag[-1], bag[0]
        self.word = self.last[category] = bag.pop()
        self.clue = bank[self.word]
        self.left = self.limit = LEVELS[difficulty]
        self.used: list[str] = []
        self.points = self.combo = 0
        self.hinted = False
        self.result = ""

    @property
    def pattern(self) -> str:
        """Reveal every occurrence of guessed letters."""
        return "".join(c if c in self.used else "_" for c in self.word)

    def finish(self, won: bool) -> None:
        """Commit a completed round only once."""
        if self.result:
            return
        self.result = "Won" if won else "Lost"
        self.streak = self.streak + 1 if won else 0
        if won:
            self.points += 50
        else:
            self.left = 0
        self.score += self.points

    def guess(self, key: str) -> bool:
        """Accept one fresh ASCII letter and award a capped combo."""
        c = key.lower()
        if self.result or len(c) != 1 or c not in ascii_lowercase or c in self.used:
            return False
        self.used.append(c)
        if c in self.word:
            self.combo += 1
            self.points += 10 * min(3, self.combo)
            if "_" not in self.pattern:
                self.finish(True)
        else:
            self.penalty()
        return True

    def penalty(self) -> None:
        """Charge one attempt and break the combo."""
        if self.result:
            return
        self.combo = 0
        self.left -= 1
        if not self.left:
            self.finish(False)

    def hint(self) -> None:
        """Charge for the first hint only."""
        if not self.result and not self.hinted:
            self.hinted = True
            self.penalty()

    def suggest(self) -> tuple[int, list[tuple[str, float]]]:
        """Rank by candidate coverage, counting each letter once per word."""
        if self.result:
            return 0, []
        pattern = self.pattern
        candidates = [
            w
            for w in self.words[self.category]
            if len(w) == len(pattern)
            and "".join(c if c in self.used else "_" for c in w) == pattern
        ]
        counts = Counter(c for w in candidates for c in set(w).difference(self.used))
        return len(candidates), [
            (c, counts[c] / len(candidates))
            for c in sorted(counts, key=lambda c: (-counts[c], c))[:3]
        ]
