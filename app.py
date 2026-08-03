from flask import Flask, render_template, url_for, request, redirect
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return render_template('index.html') 


@app.route('/submit', methods=['POST'])
def submit():
    
    name = request.form['name']
    age = request.form['age']
    parent = request.form['parent']


    if name == "" or age == "" or parent == "":
        return "please fill in all fields"

    connection = sqlite3.connect("student.db")

    cursor = connection.cursor()
    
    cursor.execute("""
        INSERT INTO students(name, age, parent)
        VALUES (?, ?, ?)
    """, (name, age, parent))

    connection.commit()

    connection.close()

    student = {
            "name": name,
            "age": age,
            "parent": parent
        }

    return render_template(
        "success.html", student=student)

@app.route('/students')
def student():
    connection = sqlite3.connect("student.db")
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    connection.close()

    return render_template("students.html", students=students)

@app.route('/update/<int:id>',
methods=['POST'])
def update(id):
    name = request.form['name']
    age = request.form['age']
    parent = request.form['parent']

    connection = sqlite3.connect("student.db")
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE students
        SET name = ?, age = ?, parent = ?
        WHERE id = ?
    """, (name, age, parent, id))

    connection.commit()
    connection.close()

    return redirect('/students')

@app.route('/edit/<int:id>')
def edit(id):
    connection = sqlite3.connect("student.db")

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students WHERE id = ?", (id,))
    student = cursor.fetchone()
    connection.close()

    return render_template("edit.html", student=student)

@app.route('/delete/<int:id>')
def delete(id):

    connection = sqlite3.connect("student.db")

    cursor = connection.cursor()

    cursor.execute("DELETE FROM students WHERE id = ? " , (id,))

    connection.commit()
    connection.close()
    return redirect('/students')

if __name__ == "__main__":
    app.run(debug=True)
   



   