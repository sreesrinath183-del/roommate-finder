from flask import Flask, render_template, request

app = Flask(__name__)

# Dummy room data
rooms = [
    {"name": "Sunny Apartment", "location": "New York", "price": "$500", "preference": "Non-smoker"},
    {"name": "Cozy Loft", "location": "Los Angeles", "price": "$600", "preference": "Pet friendly"},
    {"name": "Modern Flat", "location": "Chicago", "price": "$550", "preference": "Vegetarian"},
]

@app.route('/')
def home():
    return render_template('index.html', rooms=rooms)

@app.route('/search', methods=['POST'])
def search():
    pref = request.form.get("preference")
    results = [room for room in rooms if pref.lower() in room["preference"].lower()]
    return render_template('search.html', results=results, preference=pref)

if __name__ == '__main__':
    app.run(debug=True)

