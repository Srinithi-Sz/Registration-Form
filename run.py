from flask import Flask, render_template, request
import pymysql

app = Flask(__name__)

# Database connection function
def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="details",
        cursorclass=pymysql.cursors.DictCursor
    )

# Route for registration
@app.route('/', methods=['GET', 'POST'])
def register():
    message = None

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO student (name, email, password) VALUES (%s, %s, %s)",
            (name, email, password)
        )

        conn.commit()
        cursor.close()
        conn.close()

        message = f"User {name} registered successfully!"

    return render_template("form.html", message=message)

# Run app
if __name__ == "__main__":
    app.run(debug=True)
