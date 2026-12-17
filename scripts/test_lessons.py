"""Offline checks for the authored Latinviva teaching fixtures. No model calls."""

from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read_rows(skill, file, columns):
    path = ROOT / "skills" / ("latin-" + skill) / "references" / file
    lines = path.read_text(encoding="utf-8").splitlines()
    start = lines.index("| " + " | ".join(columns) + " |")
    rows = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) != len(columns) or not all(cells):
            raise ValueError(f"{path.name} has an incomplete row {line!r}")
        rows.append(cells)
    return rows


class Lessons(unittest.TestCase):
    def test_context_pairs(self):
        rows = read_rows("grammar", "analysis-guide.md",
                         ["Scene", "Constructed example", "Intended reading of puellae", "Clue and feedback"])
        self.assertEqual(len(rows), 4)
        self.assertEqual({example: case.split(",")[0] for _, example, case, _ in rows}, {
            "Puellae libros legunt.": "Nominative plural",
            "Liber puellae": "Genitive singular",
            "Puellae librum do.": "Dative singular",
            "Salvete, puellae!": "Vocative plural",
        })
        self.assertEqual(len({scene for scene, *_ in rows}), 4)

    def test_speakers_and_listeners(self):
        rows = read_rows("conversation", "teaching-guide.md",
                         ["Situation", "Prompt", "Possible reply", "What to listen for in the text"])
        self.assertEqual([row[2] for row in rows], ["Salve!", "Salvete!", "Librum lego.", "Libros legimus."])
        self.assertEqual([row[1] for row in rows[2:]], ["Quid legis?", "Quid legitis?"])

    def test_word_set(self):
        rows = read_rows("vocabulary", "starter-words.md", [
            "ID", "Dictionary form", "Gender", "Core sense for the starter exercise", "Common acceptable answer"])
        self.assertEqual([r[0] for r in rows], [f"LV{i:03d}" for i in range(1, 9)])
        self.assertEqual(len({r[1] for r in rows}), len(rows))
        for _, form, _, _, _ in rows:
            self.assertRegex(form, r"^[a-z]+, [a-z]+$")
        words = {form: senses.split(" / ") for _, form, _, _, senses in rows}
        for word, answer in [("via, viae", "way"), ("terra, terrae", "land"),
                             ("liber, libri", "book"), ("porta, portae", "gateway")]:
            self.assertIn(answer, words[word])

    def test_original_outcomes(self):
        rows = read_rows("vocabulary", "starter-words.md",
                         ["Original outcome", "When to record it"])
        self.assertCountEqual([name for name, _ in rows],
                              ["Independent", "Hinted", "Revealed", "Skipped", "Missed"])


if __name__ == "__main__":
    unittest.main()
