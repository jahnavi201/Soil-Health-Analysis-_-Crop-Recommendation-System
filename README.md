# Soil Health Analysis and Crop Recommendation System

Updated version of your uploaded `crop_ai_project.zip`.

## What's kept from your previous project
- Existing `model.pkl` Decision Tree model
- Existing soil, water, season and crop encoders (`soil.pkl`, `water.pkl`, `season.pkl`, `crop.pkl`)
- Existing `dataset.csv`
- Existing crop knowledge/rule-based suggestion concept
- Existing pH screening rule (below 4.5 or above 8.5)

## What's added
- Modern responsive home page with an agriculture photograph
- Separate Soil Analysis form and result
- Separate Crop Recommendation form and result
- About page
- Feedback page (saved locally to `data/feedback.csv`)
- English / Telugu toggle
- Removed old single-form homepage and contact page
- Automatic browser opening at http://127.0.0.1:5000 when started

## Run on Windows
1. Extract the ZIP file.
2. Double-click `run.bat`.
3. The first run creates a Python virtual environment and installs packages. Internet is needed for this first installation.
4. The website opens in your default browser at `http://127.0.0.1:5000`.
5. Keep the black terminal window open while using the website. Close it to stop the local server.

If the browser does not open automatically, manually visit `http://127.0.0.1:5000`.

## Important notes
- The existing model and dataset from your uploaded project are reused; they have not been replaced with a newly verified local dataset.
- Telugu toggle translates the website navigation, headings, buttons and selected interface text. Some generated ML/problem/suggestion text may remain in English.
- The photo on the home page loads from Unsplash, so internet is needed to display it.
- The pH limits are project screening rules, not universal agricultural rules.
- This is an educational prototype. It does not perform laboratory soil testing and does not guarantee yield. Verify real farm decisions with a soil-testing laboratory and local agricultural experts.


### Feedback storage
Submitted feedback is saved locally in `data/feedback.csv`. The application creates the `data` folder automatically on the first submission. This is local storage on the laptop running Flask, not an online cloud database.
