### Building URL dynamically
### variable rule
### JInja Template Engine 

from flask import Flask,render_template,request, redirect,url_for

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


@app.route("/submit",methods=['GET','POST'])
def submit():
    if request.method=='POST':
        name = request.form['name']
        return f"Hello {name}!"
    return render_template("form1.html")


## variable rule
# @app.route("/success/<score>")
# def success(score):
#     return "The marks you got is" + score ## by default it was a string value but what if we need to get int values

# @app.route("/success/<int:score>") ## we have defined a rule for the parameter we are passing in this case int:score 
# means integer only
# def success(score):
#     return "The marks you got is" + str(score) ## concatenation can't happen like this then because we have given so it will cause error if we
## score only so we need to type case this using str(score)

##Building URL dynamically
@app.route("/success/<int:score>")
def success(score):
    res=""
    if score>50:
        res="PASSED"
    else:
        res="FAILED"

    return render_template('result.html',results=res) ## we are sending the result to a custom html file which we have created
## in which we are passing the res as results parameter.
### jinja2 Template Engine
'''
{{}} -> Expression to output in html
{%...%} -> conditions, for, while loops etc
{#...#} -> This for single line comments
'''

### this is for showing it with for conditions so in result1.html we are writing that
@app.route("/successres/<int:score>")
def successres(score):
    res=""
    if score>50:
        res="PASSED"
    else:
        res="FAILED"
    
    exp ={"score":score,"res":res}

    return render_template('result1.html',results=exp)

## let's try with if condition inside html file
@app.route("/successif/<int:score>")
def successif(score):
    return render_template('result2.html',results=score)

## Building URL dynamically
@app.route("/fail/<int:score>")
def fail(score):
    return render_template('result.html',results=score)

@app.route("/submit1",methods=['POST','GET'])
def get_result():
    total_score=0
    if request.method=='POST':
        science=float(request.form['science'])
        maths=float(request.form['maths'])
        c=float(request.form['c'])
        data_science=float(request.form['datascience'])
        total_score=(science+maths+c+data_science)/4
    else:
        return render_template('getresults.html')
    
    return redirect(url_for('successres',score=total_score)) ## this redirects to another route where total_score was passed inside it
## to check the conditions

if __name__=="__main__":
    app.run(debug=True)