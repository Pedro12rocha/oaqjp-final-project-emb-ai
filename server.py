"""Flask web server for the EmotionDetection application.

Static analysis: python3 -m pylint server.py
"""

from flask import Flask, render_template, request

from EmotionDetection import emotion_detector

app = Flask(__name__)
INVALID_TEXT = "Invalid text! Please try again!"


@app.route("/emotionDetector")
def detect_emotion():
    """Analyze the input and return the formatted emotion scores."""
    text_to_analyze = request.args.get("textToAnalyze", "")
    if not text_to_analyze.strip():
        return INVALID_TEXT

    result = emotion_detector(text_to_analyze)
    if result["dominant_emotion"] is None:
        return INVALID_TEXT

    return (
        "For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )


@app.route("/")
def render_index_page():
    """Render the application home page."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
