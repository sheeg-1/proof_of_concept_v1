
import sqlite3

def create_database():

    # Connect to database (creates it if it doesn't exist)
    connection = sqlite3.connect("responses.db")

    # Create a cursor to execute SQL commands
    cursor = connection.cursor()

    # Create a table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS responses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question1 INTEGER,
            question2 INTEGER,
            question3 INTEGER,
            final_grade INTEGER
        )
    """)

    # Save changes and close connection
    connection.commit()
    connection.close()


def save_response(answer1, answer2, answer3, final_grade):

    connection = sqlite3.connect("responses.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO responses (question1, question2, question3, final_grade)
        VALUES (?, ?, ?, ?)
    """, (answer1, answer2, answer3, final_grade))

    connection.commit()
    connection.close()


# Create database when this script runs
create_database()
