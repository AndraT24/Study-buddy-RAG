import psycopg2 as p
from pgvector.psycopg2 import register_vector


try:
    connection = p.connect(database="study_buddy", user="andrat")
    register_vector(connection)

except p.Error as e:
    print(f"Database connection failed: {e}")
    raise