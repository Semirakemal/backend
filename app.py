from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html", name="semira", age=22, country="assam")
@app.route('/about')
def about():
    return render_template("home.html", is_logged_in=False)

@app.route('/contact')
def contact():
   students = ["ali", "Sara", "Ahmed", "Abel"]
   return render_template("contact.html", students=students)

@app.route('/sem')
def sem():
   return ("gobez")

@app.route('/co')
def co():
   return render_template("co.html")

@app.route('/submit', methods=['POST'])
def submit():
   username = request.form['username']
   if username == "":
      return "please enter your name"
    
   return render_template('success.html', username=username
                          )

if __name__ == '__main__':
  app.run(debug=True)
