from flask import Flask

'''
It create an instance of Flask class,
which will your WSGI(Web Server gateway interface) application
'''

## WSGI application
app = Flask(__name__)

@app.route("/") ##decorator, so when we go to the / url then it will hit the welcome function and it will show it 
def welcome():
    return "Welcome to the  best Flask Course. This should be an amazing course"

@app.route("/index")
def index_welcome():
    return "Hey welcome to the index page" ## we can create any number of routes like this

#http://127.0.0.1:5000/index will give this message.

if __name__ == "__main__": ## entry point of any .py file, from here execution starts.
    app.run(debug=True) ## we also can put host and debug inside app.run(), by default local host we can use any port as well.

## use of debug = True, so when we are writing programs it is not always possible for us to restart it every time to see changes,
## what debug= True will do is it will automatically run the updated program if we use this.
# this kind of restart will happen.
# * Debugger is active!
#  * Debugger PIN: 261-589-210
#  * Detected change in 'C:\\Users\\Vikrant Yadav\\Desktop\\AIML\\Python\\Flask\\flask\\app.py', reloading
#  * Restarting with stat
#  * Debugger is active!
#  * Debugger PIN: 261-589-210