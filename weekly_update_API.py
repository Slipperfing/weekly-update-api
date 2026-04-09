from flask import Flask, request, jsonify
from collections import defaultdict

app = Flask(__name__)

@app.route('/weekly-update', methods=['POST'])
def weekly_update():
    data = request.json
    client = data.get("client_name")
    tasks = data.get("tasks", [])

    grouped = defaultdict(list)
    for t in tasks:
        grouped[t["category"]].append(t)

    message = f"Hi {client},\n\nHere’s your weekly update:\n\n"

    for category, items in grouped.items():
        message += f"{category}:\n"
        for i in items:
            message += f"- {i['task']} (Due: {i['due']})\n"
        message += "\n"

    message += "Best regards"

    return jsonify({"email_body": message})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)