from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/contact', methods=['POST'])
def contact():

    data = request.json

    if os.path.exists("messages.json"):
        with open("messages.json","r") as f:
            messages = json.load(f)
    else:
        messages = []

    messages.append(data)

    with open("messages.json","w") as f:
        json.dump(messages,f,indent=4)

    return jsonify({"message":"Message Saved Successfully"})

if __name__ == '__main__':
    app.run(debug=True)
