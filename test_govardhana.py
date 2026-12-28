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
        for other in [dict(episode, appearances=1), dict(episode,title="Vishnu frees Gajendra")]:
            with self.assertRaises(RuntimeError):
                scriptgen.write_standalone("mythology", other, [])

    @patch.object(scriptgen, "LANGUAGE", "te")
    @patch.object(scriptgen, "gemini_json", side_effect=RuntimeError("offline"))
    def test_second_episode_has_valid_first_telling(self, generate):
        previous = [{"topic":"Krishna lifts Govardhana"}]
        episode = devotional.slot_episode(previous, None)
        self.assertEqual(episode["title"], "Shiva drinks the poison")
        s = scriptgen.write_standalone("mythology", episode, [])
        generate.assert_not_called()
        self.assertEqual(len(s["scenes"]), 10)
        s["display_title"] = discovery.title_for(s, "te")
        self.assertTrue(publication.check(s, previous))
        with self.assertRaises(RuntimeError):
            scriptgen.write_standalone("mythology", dict(episode, appearances=1), [])
