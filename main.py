from flask import Flask
from datetime import datetime
from flask import render_template


app = Flask(__name__)

name = "NN"
time = datetime.now()


news_items = {
    1: {'id': 1, 
        'title': 'COVID-19 update', 
        'body': 'This is a news on COVID-19'},
    2: {'id': 2, 
        'title': 'Facemasks found', 
        'body': 'Recent news on facemask production'},
    3: {'id': 3,
        'title':'Python 4', 
        'body':'Python 4 will be out soon.... this is FAKE'},
}

@app.route("/")
def index():
    # ...
    return render_template('index.html', 
                           name=name, 
                           time=time,
                           news_items=news_items.values())
    
def hello_world():
    return "<p>Good Bssye</p>"

@app.route("/hello/")
def hello_world1():
    return "<p>Jenta want to walk mountain</p>"


