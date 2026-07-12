import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


def save_analysis(query, query_type, assessment, insights):

    connection = get_connection()
    cursor = connection.cursor()

    sql = """
    INSERT INTO analysis_history
    (query_text, query_type, assessment, insights)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(
        sql,
        (
            query,
            query_type,
            assessment,
            "\n".join(insights)
        )
    )

    connection.commit()

    cursor.close()
    connection.close()


def get_analysis_history():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            id,
            query_type,
            assessment,
            analyzed_at
        FROM analysis_history
        ORDER BY analyzed_at DESC
    """)

    history = cursor.fetchall()

    cursor.close()
    connection.close()

    return history