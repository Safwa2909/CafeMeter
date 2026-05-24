from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = 'cafe.db'


def init_db():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS coffees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            image TEXT NOT NULL,
            description TEXT NOT NULL,
            votes INTEGER DEFAULT 0
        )
    ''')

    cursor.execute("SELECT COUNT(*) FROM coffees")
    count = cursor.fetchone()[0]

    if count == 0:

        coffees = [

            (
                'Cappuccino',
                'https://images.unsplash.com/photo-1509042239860-f550ce710b93',
                'Rich espresso blended with steamed milk foam.',
                0
            ),

            (
                'Latte',
                'https://images.unsplash.com/photo-1495474472287-4d71bcdd2085',
                'Creamy milk coffee with smooth flavor.',
                0
            ),

            (
                'Espresso',
                'https://images.unsplash.com/photo-1511920170033-f8396924c348',
                'Strong and bold concentrated coffee shot.',
                0
            ),

            (
                'Mocha',
                'https://images.unsplash.com/photo-1517701604599-bb29b565090c',
                'Chocolate flavored coffee loved by many.',
                0
            )

        ]

        cursor.executemany('''
            INSERT INTO coffees (name, image, description, votes)
            VALUES (?, ?, ?, ?)
        ''', coffees)

    conn.commit()
    conn.close()


@app.route('/')
def home():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM coffees")
    coffees = cursor.fetchall()

    conn.close()

    return render_template('index.html', coffees=coffees)


@app.route('/vote/<int:coffee_id>', methods=['POST'])
def vote(coffee_id):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute('''
        UPDATE coffees
        SET votes = votes + 1
        WHERE id = ?
    ''', (coffee_id,))

    conn.commit()

    cursor.execute('''
        SELECT votes FROM coffees
        WHERE id = ?
    ''', (coffee_id,))

    updated_votes = cursor.fetchone()[0]

    conn.close()

    return jsonify({
        'success': True,
        'votes': updated_votes
    })


if __name__ == '__main__':

    init_db()

    app.run(debug=True)