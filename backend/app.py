from flask import Flask, request, jsonify
import redis
from db import get_connection, init_db

app = Flask(__name__)

# Redis connection
r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

# Initialize DB
init_db()

@app.route('/score', methods=['POST'])
def add_score():
    data = request.json
    username = data['username']
    score = data['score']

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO leaderboard (username, score)
        VALUES (?, ?)
        ON CONFLICT(username)
        DO UPDATE SET score = excluded.score
    """, (username, score))

    conn.commit()
    conn.close()

    return jsonify({"message": "Score updated"})


@app.route('/leaderboard', methods=['GET'])
def get_leaderboard():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT username, score
        FROM leaderboard
        ORDER BY score DESC
        LIMIT 10
    """)

    rows = cursor.fetchall()
    conn.close()

    leaderboard = [{"username": r[0], "score": r[1]} for r in rows]

    return jsonify(leaderboard)


if __name__ == '__main__':
    app.run(debug=True)