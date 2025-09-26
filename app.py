from flask import Flask, render_template, send_from_directory
import os
from datetime import datetime
import pytz

app = Flask(__name__)

# Correctly define the path to the asset folder
ASSET_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')

# All configurable variables are now defined here in Python
# Use a specific target datetime for each event
EVENTS_DATA = [
    {
        "subtitle": "UPCOMING TOURNAMENT:",
        "title1": "FIRESTORM",
        "title2": "SHOWDOWN",
        "title1_color": "text-red-500",
        "title2_color": "text-blue-500",
        "target_datetime": datetime(2025, 10, 2, 18, 0, 0) # Example: October 2, 2025, at 18:00
    },
    {
        "subtitle": "SEASON FINALE:",
        "title1": "ELITE",
        "title2": "CHAMPIONSHIPS",
        "title1_color": "text-green-400",
        "title2_color": "text-yellow-400",
        "target_datetime": datetime(2025, 10, 9, 12, 0, 0) # Example: October 9, 2025, at 12:00
    },
    {
        "subtitle": "REGIONAL FINALS:",
        "title1": "CYBER",
        "title2": "WARRIORS",
        "title1_color": "text-cyan-400",
        "title2_color": "text-fuchsia-400",
        "target_datetime": datetime(2025, 10, 30, 9, 0, 0) # Example: October 30, 2025, at 09:00
    }
]

# Configurable data for the tournaments page
TOURNAMENTS_DATA = [
    {
        "image_url": "https://placehold.co/400x225/4b5563/ffffff?text=Tournament+Image",
        "status": "OPEN",
        "prize_pool": "$20",
        "title": "FIRESTORM SHOWDOWN",
        "date": datetime(2025, 9, 30, 19, 30, tzinfo=pytz.timezone('US/Eastern')),
        "location": "EST",
        "button_text": "REGISTER NOW",
        "button_class": "bg-blue-600 hover:bg-blue-700"
    },
    {
        "image_url": "https://placehold.co/400x225/4b5563/ffffff?text=Tournament+Image",
        "status": "LIVE NOW",
        "prize_pool": "No Prize",
        "title": "CYBER WARRIORS",
        "date": datetime(2025, 9, 25, 12, 0, tzinfo=pytz.timezone('US/Eastern')),
        "location": "EST",
        "button_text": "WATCH LIVE",
        "button_class": "bg-red-600 hover:bg-red-700"
    },
    {
        "image_url": "https://placehold.co/400x225/4b5563/ffffff?text=Tournament+Image",
        "status": "OPEN",
        "prize_pool": "No Prize",
        "title": "ELITE CHAMPIONSHIPS",
        "date": datetime(2025, 10, 5, 21, 0, tzinfo=pytz.timezone('US/Eastern')),
        "location": "EST",
        "button_text": "REGISTER NOW",
        "button_class": "bg-blue-600 hover:bg-blue-700"
    },
    {
        "image_url": "https://placehold.co/400x225/4b5563/ffffff?text=Tournament+Image",
        "status": "FINISHED",
        "prize_pool": "$10",
        "title": "FIRESTORM SHOWDOWN",
        "date": datetime(2025, 9, 15, 17, 45, tzinfo=pytz.timezone('US/Eastern')),
        "location": "EST",
        "button_text": "VIEW RESULTS",
        "button_class": "bg-gray-700 hover:bg-gray-600"
    },
    {
        "image_url": "https://placehold.co/400x225/4b5563/ffffff?text=Tournament+Image",
        "status": "OPEN",
        "prize_pool": "No Prize",
        "title": "CMCL OPEN",
        "date": datetime(2025, 10, 10, 10, 0, tzinfo=pytz.timezone('US/Eastern')),
        "location": "EST",
        "button_text": "REGISTER NOW",
        "button_class": "bg-blue-600 hover:bg-blue-700"
    },
    {
        "image_url": "https://placehold.co/400x225/4b5563/ffffff?text=Tournament+Image",
        "status": "LIVE NOW",
        "prize_pool": "$20",
        "title": "SEASON FINALE",
        "date": datetime(2025, 9, 25, 20, 0, tzinfo=pytz.timezone('US/Eastern')),
        "location": "EST",
        "button_text": "WATCH LIVE",
        "button_class": "bg-red-600 hover:bg-red-700"
    },
    {
        "image_url": "https://placehold.co/400x225/4b5563/ffffff?text=Tournament+Image",
        "status": "FINISHED",
        "prize_pool": "$10",
        "title": "RECON QUARTERLY",
        "date": datetime(2025, 9, 20, 15, 0, tzinfo=pytz.timezone('US/Eastern')),
        "location": "EST",
        "button_text": "VIEW RESULTS",
        "button_class": "bg-gray-700 hover:bg-gray-600"
    }
]

@app.route('/')
def home():
    # Calculate timedelta and format the data before passing to the template
    events_with_countdown = []
    now = datetime.now()
    for event in EVENTS_DATA:
        target_datetime = event["target_datetime"]
        time_left = target_datetime - now

        # Make sure the countdown is not negative
        if time_left.total_seconds() > 0:
            total_seconds = int(time_left.total_seconds())
            days = total_seconds // (60 * 60 * 24)
            hours = (total_seconds % (60 * 60 * 24)) // (60 * 60)
            minutes = (total_seconds % (60 * 60)) // 60

            # Create a new dictionary with countdown values for the template
            event_data = event.copy() # Avoid modifying the original list
            event_data["days"] = days
            event_data["hours"] = hours
            event_data["minutes"] = minutes
            events_with_countdown.append(event_data)

    return render_template('index.html', events=events_with_countdown)

@app.route('/tournaments')
def tournaments():
    return render_template('tournament.html', tournaments=TOURNAMENTS_DATA)

@app.route('/teams')
def teams():
    return render_template('teams.html', tournaments=TOURNAMENTS_DATA)

@app.route('/assets/<path:filename>')
def serve_asset(filename):
    return send_from_directory(ASSET_FOLDER, filename)

if __name__ == '__main__':
    app.run(debug=True)
