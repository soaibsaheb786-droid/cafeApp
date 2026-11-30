from flask import flask


@app.route('/')
def home():
    return "Welcome to cafe app";
@app.route('/login')
def login():
    return "Login successful"
@app.route('/order')
def order():
    return "Order placed successfully"
if __name__ == '__main__':
    app.run(debug=True)
