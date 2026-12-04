from flask import Flask, render_template, request
from google import genai
from dotenv import load_dotenv
import os
import html

application = Flask(__name__)

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


@application.route('/')
def home():
    return render_template('home.html')


@application.route('/about')
def history():
    return render_template('about.html')


@application.route('/contact')
def contact():
    return render_template('contact.html')


@application.route('/result', methods=['POST'])
def result():

    ingredients = request.form['ingredients']
    cuisine = request.form['cuisine']
    diet = request.form['diet']

    prompt = f"""
Generate a recipe using:

Ingredients: {ingredients}
Cuisine: {cuisine}
Dietary Preference: {diet}

Return ONLY valid HTML.

Format:

<h2>Recipe Name</h2>

<h3>Ingredients</h3>
<ul>
<li>Ingredient 1</li>
<li>Ingredient 2</li>
</ul>

<h3>Instructions</h3>
<ol>
<li>Step 1</li>
<li>Step 2</li>
</ol>

<h3>Cooking Time</h3>
<p>30 minutes</p>

<h3>Serving Size</h3>
<p>4 servings</p>

<h3>Chef's Tip</h3>
<p><i>Helpful tip here</i></p>

Use <b> for important ingredients.
Do not use markdown.
Do not use code blocks.
Return only HTML.
"""

    response = client.models.generate_content(
        model="models/gemini-3.5-flash",
        contents=prompt
    )

    recipe = html.unescape(response.text)

    return render_template(
        "result.html",
        recipe=recipe
    )


if __name__ == '__main__':
    application.run(host='0.0.0.0', port=5000, debug=True)