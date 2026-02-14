# Flask Weather App

A real-time weather application built with Flask that allows users to search for weather information by city name.

## Features

✨ **Weather Information Display:**
- 🌡️ Current temperature in Celsius
- 🌤️ Weather condition with emoji icon
- 🕐 Local time in the searched city
- 💧 Humidity percentage
- 💨 Wind speed (km/h)
- 📍 Timezone information

✨ **User-Friendly Features:**
- Simple city name search
- Beautiful gradient UI design
- Real-time API data from Open-Meteo
- Proper error handling with helpful messages
- Responsive design for mobile devices
- No API key required!

## Project Structure

```
agent-sandbox/
├── app.py                  # Main Flask application with API integrations
├── requirements.txt        # Project dependencies
├── venv/                   # Virtual environment
├── templates/
│   ├── base.html          # Base template with navigation
│   ├── weather.html       # Weather search and display
│   └── error.html         # Error page
└── static/
    └── css/
        └── style.css      # Beautiful gradient styling
```

## Installation & Setup

### 1. Activate Virtual Environment

```bash
cd /Users/sunilparida/AI-Lab/projects/agent-sandbox
source venv/bin/activate
```

### 2. Install Dependencies (if not already installed)

```bash
pip install -r requirements.txt
```

### 3. Run the Application

```bash
python app.py
```

### 4. Access the App

Open your browser and navigate to:
```
http://127.0.0.1:5000
```

## How to Use

1. **Enter a City Name:** Type any city name in the search box (e.g., London, New York, Tokyo)
2. **Click Search:** Press the "Search" button
3. **View Weather Data:** See the current weather, temperature, local time, humidity, and wind speed

## API Integration

The app uses **Open-Meteo API** which is:
- ✅ Completely free
- ✅ No API key required
- ✅ Accurate and reliable
- ✅ Rate-limited friendly

### APIs Used:
1. **Geocoding API:** `https://geocoding-api.open-meteo.com/`
   - Converts city names to latitude/longitude coordinates

2. **Weather Forecast API:** `https://api.open-meteo.com/`
   - Fetches current weather data including temperature, humidity, and weather conditions

## Code Structure

### Main Routes

| Route | Method | Purpose |
|-------|--------|---------|
| `/` | GET | Display weather search form |
| `/weather` | GET, POST | Search weather and display results |

### Key Functions

```python
geocode_city(city_name)      # Convert city name to coordinates
get_weather(latitude, longitude)  # Fetch weather data from API
get_local_time(timezone)     # Get local time for the city
```

### Weather Code Mapping

The app maps weather codes to descriptions and emojis:
- 0 → Clear sky ☀️
- 1-3 → Various cloud conditions 🌤️☁️
- 45-48 → Fog 🌫️
- 51-65 → Rain/Drizzle 🌧️⛈️
- 71-86 → Snow/Sleet ❄️
- 95-99 → Thunderstorm ⛈️

## Error Handling

✅ **Robust Error Messages:**
- Invalid city names → "City not found" message
- API failures → User-friendly error message
- Empty input → Validation message
- Network errors → Graceful error handling

## Example Searches

Try searching for these cities:
- **London** - Check UK weather
- **New York** - Check US weather
- **Tokyo** - Check Japan weather
- **Paris** - Check France weather
- **Sydney** - Check Australia weather
- **Mumbai** - Check India weather
- **Rio de Janeiro** - Check Brazil weather

## Technology Stack

- **Backend:** Flask 3.0.0
- **HTTP Library:** requests 2.31.0
- **Server:** Werkzeug 3.0.1
- **Templating:** Jinja2
- **Styling:** CSS3 with gradients and responsive design
- **APIs:** Open-Meteo (Free, no authentication needed)

## Troubleshooting

### Port Already in Use
```bash
python app.py --port 5001
```

### Module Not Found
```bash
pip install -r requirements.txt
```

### Virtual Environment Issues
```bash
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### City Not Found
- Double-check the spelling
- Try the English name of the city
- Some smaller cities may not be available

## Future Enhancements

- [ ] Add forecast data (5-day, 7-day forecast)
- [ ] Store search history
- [ ] Multi-language support
- [ ] Save favorite cities
- [ ] Dark mode toggle
- [ ] Weather alerts
- [ ] UV index and air quality data
- [ ] Precipitation probability
- [ ] Sunrise/sunset times

## Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Open-Meteo API](https://open-meteo.com/)
- [Jinja2 Template Engine](https://jinja.palletsprojects.com/)
- [Python Requests Library](https://requests.readthedocs.io/)

## License

This is a learning project. Feel free to modify and extend it!

---

**Happy Weather Checking!** 🌍🌤️
