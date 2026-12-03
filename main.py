# REVISER: structural rewrite of cat-review-akun1 for u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91 — entry output unchanged
import os

"""One-star review, written by the cat.

The review is assembled from short grievance fragments so each beat of
the joke (stolen sunbeam, blamed paws, verdict, revenge) can be tuned
independently. The assembled text is the entry verbatim.
"""

# Fragments in order; joined with no separator (each carries its own
# trailing space except the last).
REVIEW_FRAGMENTS = [
    "He moved my sunbeam for a 9 a.m. call, ",
    "then blamed the keyboard for my paws. ",
    "One star. ",
    "I ate the mouse.",
]

MAX_CHARS = 130


class Grievance:
    """One beat of the cat's complaint."""

    def __init__(self, text):
        self.text = text

    def render(self):
        return self.text


class ReviewComposer:
    """Collects grievances and renders the final review."""

    def __init__(self, fragments):
        self.grievances = [Grievance(f) for f in fragments]

    def compose(self):
        review = "".join(g.render() for g in self.grievances)
        self._validate(review)
        return review

    @staticmethod
    def _validate(review):
        if not review:
            raise ValueError("review must not be empty")
        if len(review) > MAX_CHARS:
            raise ValueError("review exceeds %d chars: %d" % (MAX_CHARS, len(review)))


def build_review():
    return ReviewComposer(REVIEW_FRAGMENTS).compose()


# The exact entry text, kept as a module constant for the writer.
TEXT = build_review()


class EntryWriter:
    """Writes the composed review to entry.txt with world-readable mode."""

    def __init__(self, out_dir=None):
        self.out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    def destination(self):
        return os.path.join(self.out_dir, "entry.txt")

    def write(self, text):
        os.makedirs(self.out_dir, exist_ok=True)
        path = self.destination()
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        os.chmod(path, 0o644)
        return path


def main():
    review = build_review()
    EntryWriter().write(review)


if __name__ == "__main__":
    main()
