import unittest

from musiccli.factories import create_genre_filter, create_duration_filter, create_bpm_filter, create_pipeline

class TestSomeFilter(unittest.TestCase):
        def test_filters_correctly(self):
                genre = create_genre_filter("rock")
                duration = create_duration_filter(210)
                bpm = create_bpm_filter(50, 150)
                pipeline = create_pipeline([genre, duration, bpm])
                tracks = [
                        {"title": "A", "genre": "rock", "duration": 200, "bpm": 120},
                        {"title": "B", "genre": "rock", "duration": 400, "bpm": 140},
                        {"title": "C", "genre": "jazz", "duration": 180, "bpm": 90},
                        ]
                result = pipeline(tracks)
                self.assertEqual(result, 'A | rock | 200 с | 120 BPM')

        def test_empty_input(self):
                self.assertEqual(create_genre_filter("rock")([]), [])
                self.assertEqual(create_duration_filter(210)([]), [])
                self.assertEqual(create_bpm_filter(50, 150)([]), [])
