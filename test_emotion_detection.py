"""Unit tests for the EmotionDetection package (these call the live Watson service)."""
import unittest

from EmotionDetection.emotion_detection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    """Check the dominant emotion detected for one statement per emotion."""

    def assert_dominant(self, statement, expected):
        """Assert that the statement's dominant emotion is the expected one."""
        self.assertEqual(emotion_detector(statement)['dominant_emotion'], expected)

    def test_joy(self):
        """A glad statement is joy."""
        self.assert_dominant('I am glad this happened', 'joy')

    def test_anger(self):
        """A mad statement is anger."""
        self.assert_dominant('I am really mad about this', 'anger')

    def test_disgust(self):
        """A disgusted statement is disgust."""
        self.assert_dominant('I feel disgusted just hearing about this', 'disgust')

    def test_sadness(self):
        """A sad statement is sadness."""
        self.assert_dominant('I am so sad about this', 'sadness')

    def test_fear(self):
        """An afraid statement is fear."""
        self.assert_dominant('I am really afraid that this will happen', 'fear')


if __name__ == '__main__':
    unittest.main()
