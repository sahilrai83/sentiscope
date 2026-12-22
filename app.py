"""SentiScope - developed by Sahil Rai."""
from flask import Flask, render_template, request
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 200_000
analyzer = SentimentIntensityAnalyzer()


def analyse(line):
    s = analyzer.polarity_scores(line)
    c = s["compound"]
    label = "Positive" if c >= 0.05 else "Negative" if c <= -0.05 else "Neutral"
    return {"text": line, "label": label, "score": c}


@app.route("/", methods=["GET", "POST"])
def home():
    text = request.form.get("text", "").strip()
    rows = [analyse(l.strip()) for l in text.splitlines() if l.strip()]
    counts = {k: sum(r["label"] == k for r in rows)
              for k in ("Positive", "Neutral", "Negative")}
    error = "Enter at least one review." if request.method == "POST" and not rows else None
    return render_template("index.html", text=text, rows=rows,
                           counts=counts, error=error)


if __name__ == "__main__":
    app.run()
