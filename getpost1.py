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
    return render_template("form1.html")

@app.route("/submit",methods=['GET','POST'])
def submit():
    if request.method=='POST':
        name = request.form['name']
        return f"Hello {name}!"
    return render_template("form1.html")

if __name__=="__main__":
    app.run(debug=True)


## so in this case i will go to form using /form it will use a GET request and show me the form1.html
## but i have used an action="/submit" in the form1.html which forces the route to /submit once i click the submit button and then I get
## Hello {name} from this route not from the /form itself like in the previous code we did.
## we can add our url using that action parameter that is why it is useful.

# When you go to /form
# → A GET request is made to /form
# → Flask serves form1.html (the HTML form)

# Inside form1.html, the form has:

# <form action="/submit" method="post">
# → So when you click Submit, the browser sends a POST request to /submit

# Flask then handles this POST request using a different route:

# @app.route("/submit", methods=['POST'])
# That’s why you get the response from the /submit route, not from /form like in the previous example.