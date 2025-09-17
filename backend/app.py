from flask import Flask, jsonify
import os
import psycopg2
from psycopg2.extras import RealDictCursor
import time

app = Flask(__name__)


def get_db_connection():
    conn = psycopg2.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        database=os.environ.get("DB_NAME", "postgres"),
        user=os.environ.get("DB_USER", "postgres"),
        password=os.environ.get("DB_PASSWORD", "postgres"),
        port=os.environ.get("DB_PORT", "5432"),
    )
    return conn


@app.route("/healthz")
def health_check():
    try:
        # Test database connection
        conn = get_db_connection()
        conn.close()
        return jsonify({"status": "healthy"}), 200
    except Exception as e:
        return jsonify({"status": "unhealthy", "error": str(e)}), 500


@app.route("/users")
def get_users():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM users;")
    users = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(list(users))

@app.route("/test/multiple-queries")
def multiple_queries():
    """Test endpoint for multiple queries in one connection"""
    start_time = time.time()
    results = []
    try:
        conn = get_db_connection()
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            for _ in range(5):
                cur.execute("SELECT NOW();")
                results.append(cur.fetchone())
                time.sleep(0.1)
        conn.close()
        end_time = time.time()
        return jsonify({
            "results": results,
            "execution_time": end_time - start_time
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            user_name VARCHAR(100) NOT NULL
        );
    """
    )

    cur.execute("SELECT COUNT(*) FROM users;")
    if cur.fetchone()[0] == 0:
        cur.execute(
            """
            INSERT INTO users (user_name) VALUES 
            ('John Doe'),
            ('Jane Smith');
        """
        )

    conn.commit()
    cur.close()
    conn.close()

    app.run(host="0.0.0.0", port=5000)
