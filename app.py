from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "your api key"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/weather", methods=["POST"])
def weather():
    city = request.form["city"]
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            weather_data = {
                "city": data["name"],
                "temp": data["main"]["temp"],
                "condition": data["weather"][0]["description"],
                "humidity": data["main"]["humidity"],
                "wind": data["wind"]["speed"]
            }
            return render_template("weather.html", weather=weather_data)
        else:
            return render_template("index.html", error="City not found!!")
    except:
        return render_template("index.html", error="No internet connection!!")


if __name__ == "__main__":
    app.run(debug=True)
