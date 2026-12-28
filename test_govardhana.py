import unittest
from unittest.mock import patch
import devotional, scriptgen, publication, discovery

class GovardhanaTests(unittest.TestCase):
    @patch.object(scriptgen, "LANGUAGE", "te")
    @patch.object(scriptgen, "gemini_json", side_effect=RuntimeError("models unavailable"))
    def test_fallback_only_for_first_telling(self, generate):
        episode = devotional.slot_episode([], None)
        script = scriptgen.write_standalone("mythology", episode, [])
        self.assertEqual(len(script["scenes"]), 10)
        script["display_title"] = discovery.title_for(script,"te")
        self.assertTrue(publication.check(script, []))
        for other in [dict(episode, appearances=1), dict(episode,title="Shiva drinks the poison")]:
            with self.assertRaises(RuntimeError):
                scriptgen.write_standalone("mythology", other, [])
