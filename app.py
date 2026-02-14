from flask import Flask, render_template, request, jsonify
import requests
from datetime import datetime
import math

app = Flask(__name__)

# Weather code to description and emoji mapping
WEATHER_CODES = {
    0: ('Clear sky', '☀️'),
    1: ('Mainly clear', '🌤️'),
    2: ('Partly cloudy', '⛅'),
    3: ('Overcast', '☁️'),
    45: ('Foggy', '🌫️'),
    48: ('Foggy', '🌫️'),
    51: ('Light drizzle', '🌧️'),
    53: ('Moderate drizzle', '🌧️'),
    55: ('Dense drizzle', '🌧️'),
    61: ('Slight rain', '🌧️'),
    63: ('Moderate rain', '🌧️'),
    65: ('Heavy rain', '⛈️'),
    71: ('Slight snow', '❄️'),
    73: ('Moderate snow', '❄️'),
    75: ('Heavy snow', '❄️'),
    77: ('Snow grains', '❄️'),
    80: ('Slight rain showers', '🌧️'),
    81: ('Moderate rain showers', '🌧️'),
    82: ('Violent rain showers', '⛈️'),
    85: ('Slight snow showers', '❄️'),
    86: ('Heavy snow showers', '❄️'),
    95: ('Thunderstorm', '⛈️'),
    96: ('Thunderstorm with hail', '⛈️'),
    99: ('Thunderstorm with hail', '⛈️'),
}

def geocode_city(city_name):
    """Get latitude and longitude from city name"""
    try:
        url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json"
        response = requests.get(url, timeout=5)
        data = response.json()
        
        if data.get('results') and len(data['results']) > 0:
            result = data['results'][0]
            return {
                'latitude': result['latitude'],
                'longitude': result['longitude'],
                'name': result['name'],
                'country': result.get('country', ''),
                'admin1': result.get('admin1', '')
            }
        return None
    except requests.exceptions.RequestException as e:
        print(f"Geocoding error: {e}")
        return None

def get_weather(latitude, longitude):
    """Get weather data from Open-Meteo API"""
    try:
        url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m,is_day&timezone=auto"
        response = requests.get(url, timeout=5)
        data = response.json()
        
        if 'current' in data:
            current = data['current']
            weather_code = current.get('weather_code', 0)
            description, emoji = WEATHER_CODES.get(weather_code, ('Unknown', '🌍'))
            
            return {
                'temperature': current.get('temperature_2m', 'N/A'),
                'humidity': current.get('relative_humidity_2m', 'N/A'),
                'weather_code': weather_code,
                'description': description,
                'emoji': emoji,
                'wind_speed': current.get('wind_speed_10m', 'N/A'),
                'timezone': data.get('timezone', 'Unknown'),
                'is_day': current.get('is_day', True),
                'time': current.get('time', 'N/A')
            }
        return None
    except requests.exceptions.RequestException as e:
        print(f"Weather API error: {e}")
        return None

def get_local_time(timezone):
    """Get local time for the given timezone"""
    try:
        from zoneinfo import ZoneInfo
        tz = ZoneInfo(timezone)
        local_time = datetime.now(tz)
        return local_time.strftime('%Y-%m-%d %H:%M:%S')
    except:
        try:
            # Fallback if timezone is not recognized
            from datetime import datetime as dt
            return dt.now().strftime('%Y-%m-%d %H:%M:%S')
        except:
            return 'Unable to fetch time'

@app.route('/')
def home():
    """Home page with weather search form"""
    return render_template('weather.html')

@app.route('/weather', methods=['GET', 'POST'])
def weather():
    """Search and display weather for a city"""
    weather_data = None
    city_info = None
    error_message = None
    
    if request.method == 'POST':
        city_name = request.form.get('city', '').strip()
        
        if not city_name:
            error_message = "Please enter a city name"
        else:
            # Get city coordinates
            city_info = geocode_city(city_name)
            
            if not city_info:
                error_message = f"❌ City '{city_name}' not found. Please try another city name."
            else:
                # Get weather data
                weather_info = get_weather(city_info['latitude'], city_info['longitude'])
                
                if not weather_info:
                    error_message = f"Unable to fetch weather data for {city_info['name']}. Please try again."
                else:
                    # Get local time
                    local_time = get_local_time(weather_info['timezone'])
                    
                    weather_data = {
                        'city': city_info['name'],
                        'country': city_info.get('country', ''),
                        'admin1': city_info.get('admin1', ''),
                        'temperature': weather_info['temperature'],
                        'humidity': weather_info['humidity'],
                        'description': weather_info['description'],
                        'emoji': weather_info['emoji'],
                        'wind_speed': weather_info['wind_speed'],
                        'local_time': local_time,
                        'timezone': weather_info['timezone']
                    }
    
    return render_template(
        'weather.html',
        weather_data=weather_data,
        error_message=error_message
    )

# Error handling
@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('error.html', error_code=404, error_message='Page not found'), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return render_template('error.html', error_code=500, error_message='Server error'), 500

if __name__ == '__main__':
    # Run development server with debug mode
    app.run(debug=True, host='127.0.0.1', port=5000)
