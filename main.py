## integrating html with flask web app 
from flask import Flask,render_template ##render_template will help us to redirect to a custom HTML page directly which we 
## will be creating

app = Flask(__name__)

@app.route("/")
def welcome():
    return "<html><H1>Welcome to the flask course.</H1></html."  ## we integrated HTML tags like <html> and </H1>

## but this is not correct way because we will need to write a lot of code for it.

@app.route("/index")
def index():
    return render_template("index.html") ## this render will look inside the folder we are working in and try to find a templates folder 
    ## in that it will look for a html file named index.html in this case.
    ## if it does not file the same name then it will cause the error.
    ## jinja2.exceptions.TemplateNotFound: index.html

@app.route("/about") # by default all these routes are GET
def about():
    return render_template("about.html")

if __name__=="__main__":
    app.run(debug=True)