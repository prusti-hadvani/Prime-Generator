from flask import Flask, request, jsonify
from prime_generator import generate_primes_optimized
from datetime import datetime
import sqlite3

app = Flask(__name__)

# Create an in-memory SQLite database
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# Create a table to store execution records
cursor.execute('''CREATE TABLE execution_records
                (id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                start_range INTEGER,
                end_range INTEGER,
                time_elapsed REAL,
                algorithm TEXT,
                num_primes INTEGER)''')
conn.commit()

@app.route('/generate_primes', methods=['POST'])
def generate_primes():
    start = request.json['start']
    end = request.json['end']
    algorithm = request.json.get('algorithm', 'optimized')

    # Record the start time
    start_time = datetime.now()

    if algorithm == 'optimized':
        primes = generate_primes_optimized(start, end)
    else:
        primes = generate_primes_naive(start, end)

    # Record the end time
    end_time = datetime.now()
    time_elapsed = (end_time - start_time).total_seconds()

    # Insert execution record into the database
    cursor.execute('''INSERT INTO execution_records
                    (timestamp, start_range, end_range, time_elapsed, algorithm, num_primes)
                    VALUES (?, ?, ?, ?, ?, ?)''',
                    (start_time, start, end, time_elapsed, algorithm, len(primes)))
    conn.commit()

    return jsonify(primes=primes)

if __name__ == '__main__':
    app.run(debug=True)
