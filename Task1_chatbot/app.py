from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get")
def get_bot_response():
    user_text = request.args.get('msg').lower()

    if user_text == "hi":
        return "Hello!"

    elif user_text == "how are you":
        return "I am fine!"

    elif user_text == "bye":
        return "Goodbye!"

    else:
        return "Sorry, I don't understand."

if __name__ == "__main__":
    app.run(debug=True)