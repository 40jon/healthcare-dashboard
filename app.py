from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/api/patients', methods=['GET'])
def get_patients():
    return jsonify([
        {'id': 1, 'name': 'John Doe', 'condition': 'Stable'},
        {'id': 2, 'name': 'Jane Smith', 'condition': 'Critical'}
    ])

if __name__ == '__main__':
    app.run(debug=True, port=5000)
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/api/patients', methods=['GET'])
def get_patients():
    return jsonify([
        {'id': 1, 'name': 'John Doe', 'condition': 'Stable'},
        {'id': 2, 'name': 'Jane Smith', 'condition': 'Critical'}
    ])

if __name__ == '__main__':
    app.run(debug=True, port=5000)
