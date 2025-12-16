from flask import Flask, request, render_template_string
from groq_client import generate_response
from prompt import build_prompt

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Mental Health Self-Care Planner</title>
    <style>
        body { font-family: Arial; margin: 40px; background:#f5f7fa; }
        textarea, input { width: 100%; padding: 8px; margin: 6px 0; }
        button { padding: 10px; background: #4CAF50; color: white; border: none; }
        pre { background: white; padding: 15px; }
    </style>
</head>
<body>

<h2>🧠 Mental Health Self-Care Planner (Non-Medical)</h2>

<form method="post">
    <label>Current Mood</label>
    <input name="mood" required>

    <label>Stress Level (Low / Medium / High)</label>
    <input name="stress" required>

    <label>Time Available (in minutes)</label>
    <input name="time" required>

    <label>Preferred Activities</label>
    <textarea name="activities" required></textarea>

    <button type="submit">Generate Plan</button>
</form>

{% if result %}
<h3>Your Self-Care Plan 🌱</h3>
<pre>{{ result }}</pre>
{% endif %}

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        mood = request.form["mood"]
        stress = request.form["stress"]
        time = request.form["time"]
        activities = request.form["activities"]

        prompt = build_prompt(mood, stress, time, activities)
        result = generate_response(prompt)

    return render_template_string(HTML_TEMPLATE, result=result)

if __name__ == "__main__":
    app.run(debug=True)
