"""
Database setup

Creates SQLite database if it does not exist.
"""

import sqlite3


DATABASE_NAME = "market_intelligence.db"


def get_connection():
    """
    Returns database connection
    """

    conn = sqlite3.connect(DATABASE_NAME)

    return conn


def create_tables():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS documents (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        source_type TEXT,

        source_name TEXT,

        content TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()

    conn.close()



# for any data extracted, inserting into the database
def insert_document(
    source_type,
    source_name,
    content
):
    """
    Insert document
    """

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
    """
    INSERT INTO documents
    (
        source_type,
        source_name,
        content
    )
    VALUES (?, ?, ?)
    """,
    (
        source_type,
        source_name,
        content
    )
)

    doc_id = cursor.lastrowid

    conn.commit()

    conn.close()

    return doc_id
    
    
# to fetch all data from documents
def get_all_documents():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM documents"
    )

    rows = cursor.fetchall()

    conn.close()

    return rows


def document_count():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM documents"
    )

    count = cursor.fetchone()[0]

    conn.close()

    return count


def get_document_texts():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT content
        FROM documents
        """
    )

    rows = cursor.fetchall()

    conn.close()

    return [row[0] for row in rows]

  

def get_documents_for_indexing():

    """
    Returns all document information
    required for vector indexing.
    """

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            id,
            source_type,
            source_name,
            content
        FROM documents
        """
    )

    rows = cursor.fetchall()

    conn.close()

    return rows



def delete_document(doc_id):
    """
    Delete a document from SQLite.
    """

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        """
        DELETE FROM documents
        WHERE id = ?
        """,

        (doc_id,)

    )

    conn.commit()

    conn.close()
    
    
if __name__ == "__main__":

    create_tables()

    print("Database Created")