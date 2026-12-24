
from flask import Flask, jsonify

app = Flask(__name__)


rooms = [
    {"room_id": 101, "type": "single", "Price": 1500, "available": True},
    {"room_id": 102, "type": "double", "Price": 2500, "available": False},
    {"room_id": 103, "type": "single", "Price": 1800, "available": True},
    {"room_id": 104, "type": "deluxe", "Price": 3500, "available": True},
    {"room_id": 105, "type": "double", "Price": 3000, "available": False}
]

@app.route('/')
def home():
    return jsonify({"message": "Welcome to Hotel Room Management API"})


@app.route('/rooms', methods=['GET'])
def get_rooms():
    return jsonify(rooms)


@app.route('/rooms/<int:room_id>', methods=['GET'])
def get_room_by_id(room_id):
    for room in rooms:
        if room["room_id"] == room_id:
            return jsonify(room)

    return jsonify({"message": "Room not found"}), 404


@app.route('/available', methods=['GET'])
def available_rooms():
    result = []

    for room in rooms:
        if room["available"] == True:
            result.append(room)

    return jsonify(result)


@app.route('/count', methods=['GET'])
def room_count():
    return jsonify({"total_rooms": len(rooms)})

@app.route('/price', methods=['GET'])
def rooms_above_price():
    result = []

    for room in rooms:
        if room["Price"] > 2000:
            result.append(room)

    return jsonify(result)


@app.route('/single', methods=['GET'])
def single_rooms():
    result = []

    for room in rooms:
        if room["type"].lower() == "single":
            result.append(room)

    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
