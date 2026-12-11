from flask import Flask, request, make_response
import json
import requests  # For geographic lookup

app = Flask(__name__)

@app.route('/preview')
def preview():
    ip = request.remote_addr
    user_agent = request.user_agent.string
    # Fetch geographic data (simplified example)
    geo_data = requests.get(f'https://ipapi.co/{ip}/json/').json()
    print(f"Victim IP: {ip}, User-Agent: {user_agent}, Geo: {geo_data}")
    # Return a simple PNG image
    with open('placeholder.png', 'rb') as f:
        png_data = f.read()
    response = make_response(png_data)
    response.headers['Content-Type'] = 'image/png'
    return response

if __name__ == '__main__':
    app.run(debug=True)
