from flask import Flask, render_template, request
import openai
import os
import re
from dotenv import load_dotenv
load_dotenv()


app = Flask(__name__)

# Load API key from environment variable
openai.api_key = os.getenv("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")  # <- safe

def detect_ai_score(text):
    """
    Use OpenAI to classify text and return a stronger AI probability.
    """
    try:
        prompt = f"""
        You are an AI detector. Analyze the following text and provide a clear AI-generated likelihood
        as a number between 0 and 100 (0 = definitely human, 100 = definitely AI), then a label
        "Likely AI" / "Likely Human". Respond ONLY in this format:

        <score>% - <label>

        Text:
        {text}
        """

        response = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        output = response.choices[0].message.content.strip()

        match = re.match(r"(\d+)%\s*-\s*(.*)", output)
        if match:
            percentage = int(match.group(1))
            label = match.group(2)
        else:
            percentage = 0
            label = "Unknown"

        if percentage <= 40:
            color = "green"
        elif percentage <= 70:
            color = "yellow"
        else:
            color = "red"

        return {"percentage": percentage, "label": label, "color": color}

    except Exception as e:
        return {"percentage": 0, "label": f"Error: {e}", "color": "gray"}

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    if request.method == 'POST':
        text = request.form['text']
        result = detect_ai_score(text)
    return render_template('index.html', result=result)

if __name__ == "__main__":
    app.run(debug=True)
