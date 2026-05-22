from flask import Flask, request, jsonify, send_file
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'data.db')

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS evaluations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        example_id TEXT,
        model TEXT,
        raw_output TEXT,
        is_valid_json INTEGER,
        has_all_required_keys INTEGER,
        key_accuracy REAL,
        value_accuracy REAL
    )''')
    conn.commit()
    conn.close()

app = Flask(__name__)
init_db()

@app.route('/dataset/download', methods=['GET'])
def download_dataset():
    path = os.path.join(os.getcwd(), 'data', 'curated_train.jsonl')
    if os.path.exists(path):
        return send_file(path, as_attachment=True)
    return ("dataset not found", 404)

@app.route('/evaluation/upload', methods=['POST'])
def upload_evaluation():
    payload = request.json
    required = ['example_id','model','raw_output','is_valid_json','has_all_required_keys','key_accuracy','value_accuracy']
    if not all(k in payload for k in required):
        return jsonify({'error':'missing fields'}), 400
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('''INSERT INTO evaluations (example_id, model, raw_output, is_valid_json, has_all_required_keys, key_accuracy, value_accuracy)
                   VALUES (?,?,?,?,?,?,?)''', (
        payload['example_id'], payload['model'], payload['raw_output'], int(payload['is_valid_json']), int(payload['has_all_required_keys']), float(payload['key_accuracy']), float(payload['value_accuracy'])
    ))
    conn.commit()
    conn.close()
    return jsonify({'status':'ok'})

@app.route('/evaluation/summary', methods=['GET'])
def summary():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*), SUM(is_valid_json AND has_all_required_keys) FROM evaluations')
    total, successes = cur.fetchone()
    conn.close()
    if total == 0:
        return jsonify({'total':0,'parse_success_rate':0.0})
    return jsonify({'total': total, 'parse_success_rate': successes/total if total else 0.0})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8787, debug=True)
