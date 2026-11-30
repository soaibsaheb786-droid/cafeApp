from flask import flask


@app.route('/')
def home():
    return "Welcome to cafe app";

if __name__ == '__main__':
    app.run(debug=True)
