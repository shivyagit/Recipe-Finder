# Recipe-Finder
The Recipe Finder App helps you decide what to cook with the ingredients at home. Just enter what you have, and the app suggests recipes you can prepare instantly-no extra groceries needed.  Features: quick ingredient input, instant recipes, time-saving, reduces waste, and user-friendly.

A simple Python + Streamlit web app that helps you find recipes based on the ingredients you already have!

Enter ingredients like tomato, cheese, bread Get real-time recipe suggestions using the Spoonacular API See recipe names, images, and direct links to full instructions

How to Run

Clone or download this folder If you’ve downloaded a ZIP, extract it and open the folder in a terminal.

Install required libraries pip install -r requirements.txt

Or install manually: pip install streamlit requests

Run the app on the terminal using the command:- streamlit run app.py
Files Included

recipe_finder_app/ ├── app.py ├── main.py ├── requirements.txt ├── readme.md
├── report.pdf

app.py - Main Streamlit app with UI main.py - Backend logic for fetching recipes requirements.txt - List of required Python libraries report.pdf - Project report in standard format readme.md - Instructions to run and understand the app

Notes

Make sure your internet is working (API needs it). Replace the SPOONACULAR_API_KEY in main.py with your own key if needed. The free tier of Spoonacular has limits — try not to overload it.

Future Improvements

Filter recipes by cuisine/diet Save favorite recipes Add nutrition info
