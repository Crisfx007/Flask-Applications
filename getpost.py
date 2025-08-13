## Working with HTTP Verbs get and post
from flask import Flask,render_template,request 

app = Flask(__name__)

@app.route("/")
def welcome():
    return "<html><H1>Welcome to the flask course.</H1></html." 

@app.route("/index",methods=['GET']) ## by default also it is a GET request
def index():
    return render_template("index.html") 

@app.route("/about") # by default all these routes are GET
def about():
    return render_template("about.html")

@app.route("/form",methods=['GET','POST'])
def form():
    if request.method=='POST':
        name = request.form['name']
        return f"Hello {name}!"
    return render_template("form.html")

if __name__=="__main__":
    app.run(debug=True)

# GET is simple – we ask the server for information through the URL.
# POST is used when we send data to the server so it can process it 
# (like saving or checking it) and give something back in return.
# GET:
# You go to: https://store.com/products?category=shoes
# → You're asking: "Show me all shoes."

# POST:
# You fill a form with your name and click "Submit"
# → You're saying: "Here’s my info. Save it or check it."
#POST is not only to get something back, but to also change or send something to the server.

# Action	            HTTP Method	                What happens?
# Visiting /form URL	GET	                        Shows the form (renders form.html)
# Submitting the form	POST	                    Gets the name, returns greeting