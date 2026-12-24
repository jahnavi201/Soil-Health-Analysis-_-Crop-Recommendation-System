from flask import Flask, render_template, request, redirect, url_for, flash
import joblib, os, csv, threading, webbrowser
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__)
app.secret_key = "soil-health-csp-local-key"

# Load the same trained model and label encoders from the user's previous project.
model = joblib.load(os.path.join(BASE_DIR, "model.pkl"))
soil_encoder = joblib.load(os.path.join(BASE_DIR, "soil.pkl"))
water_encoder = joblib.load(os.path.join(BASE_DIR, "water.pkl"))
season_encoder = joblib.load(os.path.join(BASE_DIR, "season.pkl"))
crop_encoder = joblib.load(os.path.join(BASE_DIR, "crop.pkl"))

CROP_KNOWLEDGE = {
    "rice": {"problems": ["High water requirement", "Waterlogging risk", "Pest attack possibility"],
             "suggestions": ["Maintain proper water level", "Improve field drainage", "Use locally recommended pest management"]},
    "paddy": {"problems": ["High water requirement", "Waterlogging risk", "Pest attack possibility"],
              "suggestions": ["Maintain proper water level", "Improve field drainage", "Use locally recommended pest management"]},
    "millet": {"problems": ["Dry soil stress", "Low rainfall may affect growth"],
               "suggestions": ["Use water carefully", "Choose locally recommended drought-tolerant varieties", "Maintain soil moisture"]},
    "millets": {"problems": ["Dry soil stress", "Low rainfall may affect growth"],
                "suggestions": ["Use water carefully", "Choose locally recommended drought-tolerant varieties", "Maintain soil moisture"]},
    "maize": {"problems": ["Nutrient deficiency risk", "Water stress sensitivity"],
              "suggestions": ["Apply nutrients based on soil-test results", "Maintain suitable irrigation"]},
    "wheat": {"problems": ["Fungal disease risk", "Moderate water requirement"],
              "suggestions": ["Follow crop rotation", "Use locally recommended disease management"]},
}
TELUGU = {
    "sandy":"ఇసుక నేల", "clay":"బంకమట్టి నేల", "loamy":"లోమీ నేల", "red":"ఎర్ర నేల",
    "alluvial":"ఒండ్రు నేల", "black":"నల్ల నేల", "low":"తక్కువ", "medium":"మధ్యస్థం", "high":"ఎక్కువ",
    "summer":"వేసవి", "winter":"శీతాకాలం", "rainy":"వర్షాకాలం",
    "rice":"వరి", "paddy":"వరి", "millet":"సజ్జలు / చిరుధాన్యాలు", "millets":"చిరుధాన్యాలు",
    "maize":"మొక్కజొన్న", "wheat":"గోధుమ", "sugarcane":"చెరకు", "groundnut":"వేరుశెనగ",
    "barley":"బార్లీ", "sorghum":"జొన్న", "vegetables":"కూరగాయలు", "tomato":"టమాటా",
    "potato":"బంగాళాదుంప", "pulses":"పప్పుధాన్యాలు", "chickpea":"శనగ", "cotton":"పత్తి", "soybean":"సోయాబీన్"
}
def soil_guidance(soil, ph, water, season):
    problems, suggestions = [], []
    if ph < 4.5:
        problems.append("The entered pH is very acidic and may affect nutrient availability.")
        suggestions.append("Confirm the pH with a laboratory soil test and ask an agricultural officer about suitable soil amendments.")
    elif ph > 8.5:
        problems.append("The entered pH is very alkaline and may affect nutrient availability.")
        suggestions.append("Confirm the pH with a laboratory soil test and seek expert advice on soil management.")
    else:
        problems.append("The entered pH is within this project's screening range; other soil properties still need testing.")
        suggestions.append("Use a soil-test report to guide nutrient and soil-management decisions.")
    if water == "low":
        problems.append("Low water availability may cause moisture stress during crop growth.")
        suggestions.append("Consider water-saving irrigation and careful irrigation scheduling.")
    elif water == "high":
        problems.append("Excess water or poor drainage may create waterlogging risk.")
        suggestions.append("Check field drainage and avoid prolonged standing water where unsuitable.")
    else:
        problems.append("Medium water availability requires irrigation planning according to crop growth stages.")
        suggestions.append("Monitor soil moisture and irrigate according to crop requirements.")
    if soil == "sandy":
        suggestions.append("Sandy soil may drain quickly; maintain organic matter based on local advice.")
    elif soil == "clay":
        suggestions.append("Check drainage and avoid working clay soil when it is very wet.")
    elif soil == "red":
        suggestions.append("Use soil-test results to plan organic matter and nutrient management.")
    else:
        suggestions.append("Maintain soil organic matter and follow soil-test-based recommendations.")
    if season == "rainy":
        suggestions.append("Monitor rainfall and field drainage during the rainy season.")
    elif season == "summer":
        suggestions.append("Choose crop varieties suited to the local summer season.")
    else:
        suggestions.append("Follow the local winter crop calendar and recommended sowing time.")
    return problems[:3], suggestions[:4]

def predict_crop(soil, ph, water, season):
    soil_v = soil_encoder.transform([soil])[0]
    water_v = water_encoder.transform([water])[0]
    season_v = season_encoder.transform([season])[0]
    pred = model.predict([[soil_v, ph, water_v, season_v]])[0]
    return str(crop_encoder.inverse_transform([pred])[0])

@app.route("/")
def home():
    return render_template("index.html", active="home")

@app.route("/soil-analysis", methods=["GET", "POST"])
def soil_analysis():
    result = None
    if request.method == "POST":
        try:
            soil = request.form["soil"].lower()
            water = request.form["water"].lower()
            season = request.form["season"].lower()
            ph = float(request.form["ph"])
            if not 0 <= ph <= 14:
                raise ValueError("Please enter a pH value between 0 and 14.")
            problems, suggestions = soil_guidance(soil, ph, water, season)
            result = {"soil":soil, "water":water, "season":season, "ph":ph,
                      "problems":problems, "suggestions":suggestions}
        except (ValueError, KeyError) as exc:
            flash(str(exc) or "Please check the entered details.", "error")
    return render_template("soil_analysis.html", active="soil", result=result)

@app.route("/recommend", methods=["GET", "POST"])
def recommend():
    result = None
    if request.method == "POST":
        try:
            name = request.form.get("name", "").strip() or "Farmer"
            soil = request.form["soil"].lower()
            water = request.form["water"].lower()
            season = request.form["season"].lower()
            ph = float(request.form["ph"])
            if not 0 <= ph <= 14:
                raise ValueError("Please enter a pH value between 0 and 14.")
            problems, suggestions = soil_guidance(soil, ph, water, season)
            crop_name = None
            warning = None
            if ph < 4.5 or ph > 8.5:
                warning = "The entered pH is outside this project's screening range. A crop prediction is not displayed. Confirm the value with a soil-testing laboratory."
            else:
                crop_name = predict_crop(soil, ph, water, season)
                crop_info = CROP_KNOWLEDGE.get(crop_name, {
                    "problems":["General crop-management risks may apply."],
                    "suggestions":["Follow local agricultural recommendations and soil-test results."]
                })
                problems = (crop_info["problems"] + problems)[:3]
                suggestions = (crop_info["suggestions"] + suggestions)[:3]
            result = {"name":name, "soil":soil, "water":water, "season":season, "ph":ph,
                      "crop":crop_name, "warning":warning, "problems":problems, "suggestions":suggestions}
        except (ValueError, KeyError) as exc:
            flash(str(exc) or "Please check the entered details.", "error")
    return render_template("recommend.html", active="recommend", result=result)

@app.route("/about")
def about():
    return render_template("about.html", active="about")

@app.route("/feedback", methods=["GET", "POST"])
def feedback():
    if request.method == "POST":
        message = request.form.get("message", "").strip()
        if not message:
            flash("Please enter your feedback.", "error")
        else:
            # Create the data folder automatically before saving feedback.
            data_dir = os.path.join(BASE_DIR, "data")
            os.makedirs(data_dir, exist_ok=True)
            file_path = os.path.join(data_dir, "feedback.csv")
            exists = os.path.exists(file_path)
            try:
                with open(file_path, "a", newline="", encoding="utf-8-sig") as f:
                    writer = csv.writer(f)
                    if not exists or os.path.getsize(file_path) == 0:
                        writer.writerow(["submitted_at", "name", "rating", "message"])
                    writer.writerow([datetime.now().isoformat(timespec="seconds"),
                                     request.form.get("name", "").strip(),
                                     request.form.get("rating", ""), message])
                flash("Thank you! Your feedback has been saved on this laptop.", "success")
                return redirect(url_for("feedback"))
            except OSError as exc:
                app.logger.exception("Could not save feedback")
                flash("Feedback could not be saved. Please check folder permissions and try again.", "error")
    return render_template("feedback.html", active="feedback")

if __name__ == "__main__":
    # Open the local website automatically after Flask starts.
    threading.Timer(1.3, lambda: webbrowser.open("http://127.0.0.1:5000")).start()
    app.run(host="127.0.0.1", port=5000, debug=False)
