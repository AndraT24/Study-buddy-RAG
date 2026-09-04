import psycopg2 as p

try:
    connection = p.connect(database="study_buddy", user="andrat")

except:
    print("Database connection unsuccessful")