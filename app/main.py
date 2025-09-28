from flask import Flask, render_template, jsonify, request
import requests
import os
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# Import our API client module
from app.api_client import WeatherAPI, JokesAPI, CatFactsAPI

# Initialize API clients
weather_api = WeatherAPI()
jokes_api = JokesAPI()
cat_facts_api = CatFactsAPI()

@app.route('/')
def home():
    """Home page with links to different features"""
    return render_template('index.html')

@app.route('/weather')
def weather_page():
    """Weather page with form to get weather data"""
    return render_template('weather.html')

@app.route('/weather/api/<city>')
def get_weather(city):
    """API endpoint to get weather data for a city"""
    try:
        weather_data = weather_api.get_weather(city)
        return jsonify({
            'success': True,
            'data': weather_data
        })
    except Exception as e:
        logger.error(f"Error fetching weather data: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Failed to fetch weather data'
        }), 500

@app.route('/jokes')
def jokes_page():
    """Page to display random jokes"""
    return render_template('jokes.html')

@app.route('/api/joke')
def get_joke():
    """API endpoint to get a random joke"""
    try:
        joke_data = jokes_api.get_random_joke()
        return jsonify({
            'success': True,
            'data': joke_data
        })
    except Exception as e:
        logger.error(f"Error fetching joke: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Failed to fetch joke'
        }), 500

@app.route('/cat-facts')
def cat_facts_page():
    """Page to display cat facts"""
    return render_template('cat_facts.html')

@app.route('/api/cat-fact')
def get_cat_fact():
    """API endpoint to get a random cat fact"""
    try:
        cat_fact = cat_facts_api.get_random_fact()
        return jsonify({
            'success': True,
            'data': cat_fact
        })
    except Exception as e:
        logger.error(f"Error fetching cat fact: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Failed to fetch cat fact'
        }), 500

@app.route('/api/status')
def api_status():
    """API endpoint to check application status"""
    return jsonify({
        'status': 'running',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    })

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return render_template('500.html'), 500

if __name__ == '__main__':
    # Get port from environment variable or default to 5000
    port = int(os.environ.get('PORT', 5000))
    # Get debug mode from environment variable or default to True for development
    debug = os.environ.get('DEBUG', 'True').lower() == 'true'
    
    app.run(host='0.0.0.0', port=port, debug=debug)