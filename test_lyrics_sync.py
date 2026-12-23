import unittest

from lyrics_sync import clean_title


class CleanTitleTests(unittest.TestCase):
    def test_removes_noise_brackets(self):
        cases = [
            ("Song (Official Audio)", "Song"),
            ("Song [Lyrics]", "Song"),
            ("Song (Official Video)", "Song"),
            ("Song (Official Music Video)", "Song"),
            ("Song (Lyric Video)", "Song"),
            ("Song (Lyrics)", "Song"),
            ("Song [Official Audio]", "Song"),
            ("Song (Audio)", "Song"),
            ("Song (Visualizer)", "Song"),
            ("Song (HD)", "Song"),
            ("Song (official audio)", "Song"),
        ]
        for title, expected in cases:
            with self.subTest(title=title):
                self.assertEqual(clean_title(title), expected)

    def test_keeps_meaningful_brackets(self):
        self.assertEqual(clean_title("Song (Live)"), "Song (Live)")
        self.assertEqual(clean_title("Song (Remix)"), "Song (Remix)")

    def test_existing_cases_still_work(self):
        self.assertEqual(clean_title("01 - Song (feat. X)"), "Song")
        self.assertEqual(clean_title("Song ft. Y"), "Song")


if __name__ == "__main__":
    unittest.main()
