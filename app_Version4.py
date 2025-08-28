from flask import Flask, jsonify
from random_10_github_users import get_10_random_users

app = Flask(__name__)

@app.route('/api/random-users', methods=['GET'])
def api_random_users():
    try:
        users = get_10_random_users()
        return jsonify({
            "success": True,
            "count": len(users),
            "users": users
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

if __name__ == "__main__":
    # VPS pe sabko access chahiye toh host="0.0.0.0" use karo
    app.run(host="0.0.0.0", port=5000, debug=False)