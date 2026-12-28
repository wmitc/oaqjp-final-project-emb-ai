# Emotion Detector

Final project: an AI-based web application that detects the emotions (anger, disgust,
fear, joy and sadness) in a piece of text using the Watson NLP library, served with Flask.

The Watson NLP endpoint is only reachable from inside the IBM Skills Network lab
environment, so run the application and its tests there.

```bash
pip install -r requirements.txt
python3 test_emotion_detection.py   # unit tests
python3 server.py                   # web app on http://localhost:5000
pylint server.py                    # static code analysis
```
