from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)

# Create database and table
def init_db():

    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

init_db()


# Home Page
@app.route('/')
def home():

    return render_template('index.html')


# Add Note API
@app.route('/add_note', methods=['POST'])
def add_note():

    data = request.get_json()

    note = data.get('note')

    if note.strip() == "":

        return jsonify({
            "message": "Empty note"
        }), 400

    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO notes (content) VALUES (?)",
        (note,)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Note saved successfully"
    })


# Get Notes API
@app.route('/get_notes', methods=['GET'])
def get_notes():

    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    )

    rows = cursor.fetchall()

    conn.close()

    notes = []

    for row in rows:

        notes.append({
            "id": row[0],
            "content": row[1]
        })

    return jsonify(notes)


# Delete Note API
@app.route('/delete_note/<int:note_id>', methods=['DELETE'])
def delete_note(note_id):

    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM notes WHERE id = ?",
        (note_id,)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Note deleted successfully"
    })


if __name__ == '__main__':

    app.run(debug=True)