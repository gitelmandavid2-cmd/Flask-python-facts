from flask import Flask
import random
spisok = [
    "Python is a coding language that lets you create applications", "Python is useful for making apps and websites", "Python can also visualize code into images and other websites"
]

app = Flask(__name__)

@app.route('/')
def hello_world():
    return '</h1>Hello, World!     </h1>' + '<a href="/random">Click here for a random fact about Python</a>'

@app.route('/random')
def random_hello():
    return '</h1>{}</h1>'.format(random.choice(spisok))

@app.route("/secret")
def secret():
    return "<h1>Ты нашёл тайную страницу!</h1>"

app.run(debug=True)